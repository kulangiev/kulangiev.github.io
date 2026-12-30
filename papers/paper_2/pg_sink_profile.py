"""
pg_sink_profile.py

D1 TEST: does a logarithmic superfluid with a point sink relax to the
Painleve-Gullstrand profile v ~ r^{-1/2}, or to laminar Bondi v ~ r^{-2}?

The v^3 dissipation law is NOT imposed. We evolve the log-GPE with an
absorbing core and a fixed-density outer reservoir, let the flow establish
itself, and MEASURE the radial velocity profile.

Discriminator (exponent p in v ~ r^-p):
    p = 0.5  -> PG / Painleve-Gullstrand   (the framework's assumed profile)
    p = 2.0  -> Bondi / laminar continuity (the null result)
    other    -> neither; report honestly

Non-relativistic log-GPE is used as a tractable proxy for the relativistic
log-KG of the framework. Units: hbar = m = rho_0 = 1.

    i dpsi/dt = [ -(1/2) lap - b ln(|psi|^2 / rho_c) ] psi

with rho_c = e * rho_0 so that V'(rho_0) = 0. Healing length xi = 1/sqrt(2b).

Run on Colab GPU (T4 is enough at N=128; use N=192 if memory allows).
Saves pg_sink_profile.png in the working directory.
"""

import numpy as np
import torch
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ----------------------------------------------------------------------
# parameters
# ----------------------------------------------------------------------
N        = 128          # grid points per side (192 if memory allows)
L        = 64.0         # box size
b        = 0.5          # log coupling -> xi = 1/sqrt(2b) = 1.0
R_sink   = 2.0          # absorbing core radius (>~ 2 xi)
gamma_s  = 0.5          # absorption rate inside core
R_res    = 0.42 * L     # reservoir shell starts here
gamma_r  = 0.3          # relaxation rate toward rho_0 in reservoir
dt       = 0.004
n_imag   = 1500         # imaginary-time steps (ground state)
n_real   = 150000       # ~6 sound-crossing times at c_s = 0.707
n_meas   = 2000         # measure every n_meas steps
seed     = 0

dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"device: {dev},  N={N},  xi={1/np.sqrt(2*b):.2f},  dx={L/N:.3f}")

# ----------------------------------------------------------------------
# grid
# ----------------------------------------------------------------------
x = (torch.arange(N, device=dev) - N // 2) * (L / N)
X, Y, Z = torch.meshgrid(x, x, x, indexing="ij")
R = torch.sqrt(X**2 + Y**2 + Z**2)
dx = L / N

k1 = 2 * np.pi * torch.fft.fftfreq(N, d=dx).to(dev)
KX, KY, KZ = torch.meshgrid(k1, k1, k1, indexing="ij")
K2 = KX**2 + KY**2 + KZ**2

rho_c = 1.0                       # mu(rho_0) = 0 with rho_0 = 1
cs = np.sqrt(b)                   # sound speed
print(f"c_s = {cs:.3f},  sound crossing time = {L/cs:.0f}")

sink_mask = (R < R_sink).to(torch.float64)
res_mask  = (R > R_res).to(torch.float64)

# small random seed perturbation: lets a tangle form if it wants to
torch.manual_seed(seed)
psi = (torch.ones((N, N, N), dtype=torch.complex128, device=dev)
       + 0.01 * (torch.randn((N, N, N), device=dev)
                 + 1j * torch.randn((N, N, N), device=dev)))

kin_half_imag = torch.exp(-0.5 * dt * 0.5 * K2)
kin_half_real = torch.exp(-0.5j * dt * 0.5 * K2)


def nonlinear_phase(psi, dt_, imag):
    # mu(rho) = +b ln(rho/rho_c)  =>  c_s^2 = rho dmu/drho = +b > 0 (stable).
    # NOTE: this is a stable generic superfluid, NOT the framework's focusing
    # log potential. It tests whether sink + tangle dissipation gives r^-1/2.
    rho = torch.abs(psi) ** 2 + 1e-16
    V = b * torch.log(rho / rho_c)
    return torch.exp(-dt_ * V) if imag else torch.exp(-1j * dt_ * V)


# ----------------------------------------------------------------------
# 1. ground state (imaginary time, no sink)
# ----------------------------------------------------------------------
for _ in range(n_imag):
    psi = torch.fft.ifftn(kin_half_imag * torch.fft.fftn(psi))
    psi = psi * nonlinear_phase(psi, dt, True)
    psi = torch.fft.ifftn(kin_half_imag * torch.fft.fftn(psi))
    psi = psi / torch.sqrt(torch.mean(torch.abs(psi) ** 2))   # fix rho_0 = 1
print(f"ground state: mean rho = {torch.mean(torch.abs(psi)**2).item():.4f}")


# ----------------------------------------------------------------------
# radial profile of the inward radial velocity
# ----------------------------------------------------------------------
def radial_velocity_profile(psi, nbins=40):
    """v_r(r), mass-flux weighted, azimuthally averaged."""
    # j = Im(psi* grad psi)  (hbar = m = 1)
    jx = torch.imag(torch.conj(psi) * torch.fft.ifftn(1j * KX * torch.fft.fftn(psi)))
    jy = torch.imag(torch.conj(psi) * torch.fft.ifftn(1j * KY * torch.fft.fftn(psi)))
    jz = torch.imag(torch.conj(psi) * torch.fft.ifftn(1j * KZ * torch.fft.fftn(psi)))
    rho = torch.abs(psi) ** 2 + 1e-16
    Rs = R + 1e-12
    j_r = (jx * X + jy * Y + jz * Z) / Rs           # radial mass flux
    v_r = j_r / rho

    r_lo, r_hi = 1.5 * R_sink, 0.95 * R_res
    edges = torch.linspace(r_lo, r_hi, nbins + 1, device=dev)
    rc, vc = [], []
    for i in range(nbins):
        m = (R >= edges[i]) & (R < edges[i + 1])
        if m.sum() > 20:
            rc.append(0.5 * (edges[i] + edges[i + 1]).item())
            vc.append(v_r[m].mean().item())
    return np.array(rc), np.array(vc)

def flux_profile(psi, nbins=40):
    """Phi(r) = 4 pi r^2 <rho v_r>.  q in Phi ~ r^q:
       q = 0    -> no distributed sink (Bondi)
       q = 1.5  -> distributed sink ~ r^-3/2, the PG-generating law"""
    jx = torch.imag(torch.conj(psi) * torch.fft.ifftn(1j * KX * torch.fft.fftn(psi)))
    jy = torch.imag(torch.conj(psi) * torch.fft.ifftn(1j * KY * torch.fft.fftn(psi)))
    jz = torch.imag(torch.conj(psi) * torch.fft.ifftn(1j * KZ * torch.fft.fftn(psi)))
    Rs = R + 1e-12
    j_r = (jx * X + jy * Y + jz * Z) / Rs
    edges = torch.linspace(1.5 * R_sink, 0.95 * R_res, nbins + 1, device=dev)
    rc, Phi = [], []
    for i in range(nbins):
        m = (R >= edges[i]) & (R < edges[i + 1])
        if m.sum() > 20:
            rmid = 0.5 * (edges[i] + edges[i + 1]).item()
            rc.append(rmid)
            Phi.append(-(4 * np.pi * rmid ** 2 * j_r[m].mean()).item())
    rc, Phi = np.array(rc), np.array(Phi)
    good = (Phi > 0) & np.isfinite(Phi)
    if good.sum() < 8:
        return rc, Phi, np.nan, np.nan
    lr, lP = np.log(rc[good]), np.log(Phi[good])
    A = np.vstack([lr, np.ones_like(lr)]).T
    coef, *_ = np.linalg.lstsq(A, lP, rcond=None)
    pred = A @ coef
    r2 = 1 - np.sum((lP - pred) ** 2) / max(np.sum((lP - lP.mean()) ** 2), 1e-30)
    return rc, Phi, coef[0], r2

def fit_exponent(r, v):
    """fit |v| ~ r^-p over the clean inflow range; return p, and R^2."""
    good = (v < 0) & np.isfinite(v)                  # inflow is negative v_r
    if good.sum() < 8:
        return np.nan, np.nan, good
    lr, lv = np.log(r[good]), np.log(-v[good])
    A = np.vstack([lr, np.ones_like(lr)]).T
    coef, res, *_ = np.linalg.lstsq(A, lv, rcond=None)
    pred = A @ coef
    ss_res = np.sum((lv - pred) ** 2)
    ss_tot = np.sum((lv - lv.mean()) ** 2)
    r2 = 1 - ss_res / ss_tot if ss_tot > 0 else np.nan
    return -coef[0], r2, good


# ----------------------------------------------------------------------
# 2. real time with sink + reservoir
# ----------------------------------------------------------------------
psi0_amp = 1.0
history = []

for step in range(1, n_real + 1):
    psi = torch.fft.ifftn(kin_half_real * torch.fft.fftn(psi))
    psi = psi * nonlinear_phase(psi, dt, False)
    psi = torch.fft.ifftn(kin_half_real * torch.fft.fftn(psi))

    # absorbing core, ramped on over t=20 to avoid a startup shock
    ramp = min(1.0, step * dt / 20.0)
    psi = psi * (1.0 - gamma_s * ramp * dt * sink_mask)

    # outer reservoir: relax amplitude back to rho_0, keep phase free
    amp = torch.abs(psi) + 1e-16
    target = amp + gamma_r * dt * (psi0_amp - amp) * res_mask
    psi = psi * (target / amp)

    if step % n_meas == 0:
        r, v = radial_velocity_profile(psi)
        p, r2, _ = fit_exponent(r, v)
        _, _, q, qr2 = flux_profile(psi)
        history.append((step * dt, p, r2))
        pv = f"p={p:6.3f}" if (np.isfinite(r2) and r2 >= 0.9) else f"p=  --- (R^2={r2:.2f})"
        qv = f"q={q:6.3f}" if (np.isfinite(qr2) and qr2 >= 0.9) else f"q=  --- (R^2={qr2:.2f})"
        print(f"t={step*dt:8.1f}   {pv}   {qv}")

# ----------------------------------------------------------------------
# 3. final profile + plot
# ----------------------------------------------------------------------
r, v = radial_velocity_profile(psi, nbins=50)
p, r2, good = fit_exponent(r, v)

print("\n" + "=" * 58)
print(f"FINAL fitted exponent  p = {p:.3f}   (R^2 = {r2:.3f})")
print("   PG   (framework)   p = 0.5")
print("   Bondi (laminar)    p = 2.0")
if np.isfinite(p):
    if abs(p - 0.5) < 0.15:
        print("   -> consistent with PG")
    elif abs(p - 2.0) < 0.3:
        print("   -> consistent with Bondi: NULL RESULT for the lead")
    else:
        print("   -> neither; report the measured value as-is")
print("=" * 58)

fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))

ax[0].loglog(r[good], -v[good], "o", ms=4, label="measured $|v_r|$")
rr = np.linspace(r[good].min(), r[good].max(), 50)
norm = (-v[good])[0] * r[good][0] ** 0.5
ax[0].loglog(rr, norm * rr**-0.5, "-", label=r"PG  $r^{-1/2}$")
norm2 = (-v[good])[0] * r[good][0] ** 2.0
ax[0].loglog(rr, norm2 * rr**-2.0, "--", label=r"Bondi  $r^{-2}$")
ax[0].set_xlabel("r"); ax[0].set_ylabel(r"$|v_r|$")
ax[0].set_title(f"radial inflow profile   (fit p = {p:.3f})")
ax[0].legend(); ax[0].grid(alpha=.3, which="both")

if history:
    h = np.array(history)
    ax[1].plot(h[:, 0], h[:, 1], "o-")
    ax[1].axhline(0.5, color="g", ls="-", label="PG 0.5")
    ax[1].axhline(2.0, color="r", ls="--", label="Bondi 2.0")
    ax[1].set_xlabel("t"); ax[1].set_ylabel("fitted p")
    ax[1].set_title("convergence of the exponent")
    ax[1].legend(); ax[1].grid(alpha=.3)

plt.tight_layout()
plt.savefig("pg_sink_profile.png", dpi=140)
print("saved pg_sink_profile.png")


def flux_profile(psi, nbins=40):
    jx = torch.imag(torch.conj(psi)*torch.fft.ifftn(1j*KX*torch.fft.fftn(psi)))
    jy = torch.imag(torch.conj(psi)*torch.fft.ifftn(1j*KY*torch.fft.fftn(psi)))
    jz = torch.imag(torch.conj(psi)*torch.fft.ifftn(1j*KZ*torch.fft.fftn(psi)))
    Rs = R + 1e-12
    j_r = (jx*X + jy*Y + jz*Z)/Rs
    edges = torch.linspace(1.5*R_sink, 0.95*R_res, nbins+1, device=dev)
    rc, Phi = [], []
    for i in range(nbins):
        m = (R >= edges[i]) & (R < edges[i+1])
        if m.sum() > 20:
            rmid = 0.5*(edges[i]+edges[i+1]).item()
            rc.append(rmid)
            Phi.append((4*np.pi*rmid**2*j_r[m].mean()).item())
    return np.array(rc), np.array(Phi)
