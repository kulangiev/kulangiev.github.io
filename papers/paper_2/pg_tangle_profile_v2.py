"""
pg_tangle_profile.py

D1 ESCAPE (C), PART 1: does a vortex tangle around a sink produce the
Painleve-Gullstrand profile v ~ r^{-1/2}, or does the flow stay Bondi?

Escape (C) claims two-fluid counterflow sustains a tangle whose dissipation
supplies the distributed sink ~ r^{-3/2} that PG requires. That claim has two
parts: (1) does a tangle produce PG at all, and (2) can counterflow sustain
one. This script tests (1), which is decisive: if an IMPOSED tangle does not
produce PG, part (2) is irrelevant and the whole turbulence route is closed.

We initialise a dense random vortex tangle (bandlimited random phase), turn on
the absorbing sink, and measure:
    p  in  |v_r| ~ r^-p        (PG 0.5,  Bondi 2.0)
    q  in  Phi(r) ~ r^q        (Bondi 0,  distributed sink 1.5)
    E_inc/E_kin                (incompressible = vortex energy fraction)
    n_vort                     (proxy vortex line density)

If p -> 2 and q -> 0 while the tangle is still alive (E_inc substantial), the
tangle does NOT generate the PG profile and escape (C) is closed.

Stable superfluid: mu = +b ln(rho/rho_c), c_s^2 = +b. Units hbar = m = rho_0 = 1.
Saves pg_tangle_profile.png.
"""

import numpy as np
import torch
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ----------------------------------------------------------------------
N        = 128
L        = 64.0
b        = 0.5           # c_s = sqrt(b) = 0.707, xi = 1/sqrt(2b) = 1.0
R_sink   = 2.0
gamma_s  = 0.5
R_res    = 0.42 * L
gamma_r  = 0.3
dt       = 0.004
k_tangle = 6             # bandlimit of the random phase -> tangle scale
n_settle = 4000          # let cores form before the sink switches on
n_real   = 150000
n_meas   = 2000
seed     = 1
# ----------------------------------------------------------------------

dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
cs  = np.sqrt(b)
print(f"device {dev}  N={N}  c_s={cs:.3f}  crossing={L/cs:.0f}  xi={1/np.sqrt(2*b):.2f}")

x = (torch.arange(N, device=dev) - N // 2) * (L / N)
X, Y, Z = torch.meshgrid(x, x, x, indexing="ij")
R = torch.sqrt(X**2 + Y**2 + Z**2)
dx = L / N
k1 = 2 * np.pi * torch.fft.fftfreq(N, d=dx).to(dev)
KX, KY, KZ = torch.meshgrid(k1, k1, k1, indexing="ij")
K2 = KX**2 + KY**2 + KZ**2
Kmag = torch.sqrt(K2)

rho_c = 1.0
sink_mask = (R < R_sink).to(torch.float64)
res_mask  = (R > R_res).to(torch.float64)

kin_half = torch.exp(-0.5j * dt * 0.5 * K2)
kin_half_i = torch.exp(-0.5 * dt * 0.5 * K2)


def nl_phase(psi, dt_, imag=False):
    rho = torch.abs(psi) ** 2 + 1e-16
    V = b * torch.log(rho / rho_c)          # stable branch: c_s^2 = +b
    return torch.exp(-dt_ * V) if imag else torch.exp(-1j * dt_ * V)


# ----------------------------------------------------------------------
# initial condition: dense random vortex tangle
# phase of a bandlimited random complex field has genuine 3D phase
# singularities -> a vortex tangle at scale ~ L/k_tangle
# ----------------------------------------------------------------------
torch.manual_seed(seed)
noise = (torch.randn((N, N, N), device=dev, dtype=torch.float64)
         + 1j * torch.randn((N, N, N), device=dev, dtype=torch.float64))
nf = torch.fft.fftn(noise)
nf = nf * (Kmag < k_tangle * 2 * np.pi / L * N / 8).to(torch.float64)
field = torch.fft.ifftn(nf)
psi = torch.sqrt(torch.tensor(1.0, dtype=torch.float64, device=dev)) * torch.exp(
    1j * torch.angle(field))

# short real-time settle so cores acquire their proper density profile
for _ in range(n_settle):
    psi = torch.fft.ifftn(kin_half * torch.fft.fftn(psi))
    psi = psi * nl_phase(psi, dt)
    psi = torch.fft.ifftn(kin_half * torch.fft.fftn(psi))
print(f"tangle settled, mean rho = {torch.mean(torch.abs(psi)**2).item():.4f}")


# ----------------------------------------------------------------------
# diagnostics
# ----------------------------------------------------------------------
def velocity_fields(psi):
    f = torch.fft.fftn(psi)
    gx = torch.fft.ifftn(1j * KX * f)
    gy = torch.fft.ifftn(1j * KY * f)
    gz = torch.fft.ifftn(1j * KZ * f)
    jx = torch.imag(torch.conj(psi) * gx)
    jy = torch.imag(torch.conj(psi) * gy)
    jz = torch.imag(torch.conj(psi) * gz)
    return jx, jy, jz


def incompressible_fraction(psi):
    """fraction of kinetic energy in the divergence-free (vortex) part of
    w = sqrt(rho) v.  Pure potential inflow -> ~0.  Tangle -> O(0.5)."""
    jx, jy, jz = velocity_fields(psi)
    rho = torch.abs(psi) ** 2 + 1e-16
    s = torch.sqrt(rho)
    wx, wy, wz = jx / s, jy / s, jz / s
    Wx, Wy, Wz = torch.fft.fftn(wx), torch.fft.fftn(wy), torch.fft.fftn(wz)
    K2s = K2 + 1e-30
    dotk = (KX * Wx + KY * Wy + KZ * Wz) / K2s
    Cx, Cy, Cz = KX * dotk, KY * dotk, KZ * dotk          # compressible part
    E_tot = torch.sum(torch.abs(Wx) ** 2 + torch.abs(Wy) ** 2 + torch.abs(Wz) ** 2)
    E_c   = torch.sum(torch.abs(Cx) ** 2 + torch.abs(Cy) ** 2 + torch.abs(Cz) ** 2)
    return float(((E_tot - E_c) / E_tot).item())


def vortex_proxy(psi):
    """proxy line density: fraction of volume with rho below 20% of mean
    (vortex cores are density holes)."""
    rho = torch.abs(psi) ** 2
    return float((rho < 0.2 * rho.mean()).to(torch.float64).mean().item())


def _bins(nbins):
    return torch.linspace(1.5 * R_sink, 0.45 * R_res, nbins + 1, device=dev)


def profiles(psi, nbins=40):
    jx, jy, jz = velocity_fields(psi)
    rho = torch.abs(psi) ** 2 + 1e-16
    Rs = R + 1e-12
    j_r = (jx * X + jy * Y + jz * Z) / Rs
    v_r = j_r / rho
    edges = _bins(nbins)
    rc, vc, Pc = [], [], []
    for i in range(nbins):
        m = (R >= edges[i]) & (R < edges[i + 1])
        if m.sum() > 20:
            rm = 0.5 * (edges[i] + edges[i + 1]).item()
            rc.append(rm)
            vc.append(float(v_r[m].mean().item()))
            Pc.append(float((-4 * np.pi * rm ** 2 * j_r[m].mean()).item()))
    return np.array(rc), np.array(vc), np.array(Pc)


def powerfit(r, y):
    g = (y > 0) & np.isfinite(y)
    if g.sum() < 8:
        return np.nan, np.nan
    lr, ly = np.log(r[g]), np.log(y[g])
    A = np.vstack([lr, np.ones_like(lr)]).T
    c, *_ = np.linalg.lstsq(A, ly, rcond=None)
    pred = A @ c
    ss = np.sum((ly - ly.mean()) ** 2)
    r2 = 1 - np.sum((ly - pred) ** 2) / ss if ss > 1e-30 else np.nan
    return c[0], r2


def flux_flatness(P):
    """relative scatter of Phi(r); small => constant flux => Bondi."""
    g = np.isfinite(P) & (P > 0)
    return float(np.std(P[g]) / np.mean(P[g])) if g.sum() > 5 else np.nan


# ----------------------------------------------------------------------
hist = []
acc_r, acc_v, acc_P, acc_n = None, None, None, 0
T_AVG_START = 180.0          # begin averaging after ~2 sound-crossing times

for step in range(1, n_real + 1):
    psi = torch.fft.ifftn(kin_half * torch.fft.fftn(psi))
    psi = psi * nl_phase(psi, dt)
    psi = torch.fft.ifftn(kin_half * torch.fft.fftn(psi))

    ramp = min(1.0, step * dt / 20.0)
    psi = psi * (1.0 - gamma_s * ramp * dt * sink_mask)

    amp = torch.abs(psi) + 1e-16
    tgt = amp + gamma_r * dt * (1.0 - amp) * res_mask
    psi = psi * (tgt / amp)

    if step % n_meas == 0:
        r, v, P = profiles(psi)
        t = step * dt
        finc = incompressible_fraction(psi)
        nv = vortex_proxy(psi)

        # time-average once the flow is established: the tangle's own
        # circulation is O(1) while the sink inflow is O(0.1), so single
        # snapshots are noise-dominated in the outer bins.
        if t >= T_AVG_START:
            if acc_r is None:
                acc_r, acc_v, acc_P, acc_n = r.copy(), v.copy(), P.copy(), 1
            elif len(r) == len(acc_r):
                acc_v = acc_v + v
                acc_P = acc_P + P
                acc_n += 1

        sp, pr2 = powerfit(r, -v)
        p_inst = -sp
        msg = (f"t={t:7.1f}  inst p={p_inst:6.2f}  "
               f"E_inc={finc:5.3f}  vort={nv:6.4f}")

        pa = qa = pr2a = qr2a = np.nan
        if acc_n >= 5:
            va, Pa = acc_v / acc_n, acc_P / acc_n
            spa, pr2a = powerfit(acc_r, -va)
            pa = -spa
            qa, qr2a = powerfit(acc_r, Pa)
            msg += (f"  || AVG(n={acc_n:3d})  p={pa:6.3f}(R2={pr2a:.2f})"
                    f"  q={qa:6.3f}(R2={qr2a:.2f})"
                    f"  scatter={flux_flatness(Pa):.3f}")
        print(msg, flush=True)
        hist.append((t, p_inst, pr2, pa, qa, finc, nv,
                     flux_flatness(P)))

# ----------------------------------------------------------------------
h = np.array(hist)
if acc_n >= 5:
    r, v, P = acc_r, acc_v / acc_n, acc_P / acc_n
    print(f"\n[final numbers are the time average over {acc_n} snapshots]")
else:
    r, v, P = profiles(psi, nbins=50)
    print("\n[WARNING: too few snapshots averaged; final numbers are a single frame]")
sp, pr2 = powerfit(r, -v)
p = -sp
q, qr2 = powerfit(r, P)

print("\n" + "=" * 62)
print(f"FINAL  p = {p:.3f} (R2={pr2:.3f})   q = {q:.3f} (R2={qr2:.3f})")
print(f"       flux scatter = {flux_flatness(P):.3f}   E_inc = {incompressible_fraction(psi):.3f}")
print("  PG:    p=0.5, q=1.5      Bondi: p=2.0, q=0 (flux scatter small)")
print("  If the tangle is alive (E_inc >> 0) and p->2, q->0:")
print("     an imposed tangle does NOT generate PG  =>  escape (C) closed.")
print("=" * 62)

fig, ax = plt.subplots(1, 3, figsize=(15, 4.2))
g = (-v > 0) & np.isfinite(v)
ax[0].loglog(r[g], -v[g], "o", ms=4, label="measured")
rr = np.linspace(r[g].min(), r[g].max(), 50)
ax[0].loglog(rr, (-v[g])[0] * r[g][0] ** 0.5 * rr ** -0.5, "-", label=r"PG $r^{-1/2}$")
ax[0].loglog(rr, (-v[g])[0] * r[g][0] ** 2.0 * rr ** -2.0, "--", label=r"Bondi $r^{-2}$")
ax[0].set_xlabel("r"); ax[0].set_ylabel(r"$|v_r|$"); ax[0].legend(); ax[0].grid(alpha=.3, which="both")
ax[0].set_title(f"velocity profile (p={p:.3f})")

gp = np.isfinite(P) & (P > 0)
ax[1].loglog(r[gp], P[gp], "o", ms=4)
ax[1].axhline(np.mean(P[gp]), ls="--", color="r", label="constant flux (Bondi)")
ax[1].loglog(rr, P[gp][0] * (rr / r[gp][0]) ** 1.5, "-", color="g", label=r"$r^{3/2}$ (PG sink)")
ax[1].set_xlabel("r"); ax[1].set_ylabel(r"$\Phi(r)$"); ax[1].legend(); ax[1].grid(alpha=.3, which="both")
ax[1].set_title(f"mass flux (q={q:.3f})")

if len(h):
    ax[2].plot(h[:, 0], h[:, 5], label=r"$E_{inc}$ fraction")
    ax[2].plot(h[:, 0], h[:, 6] * 20, label=r"vortex proxy ($\times$20)")
    ax[2].set_xlabel("t"); ax[2].legend(); ax[2].grid(alpha=.3)
    ax[2].set_title("tangle survival")

plt.tight_layout()
plt.savefig("pg_tangle_profile.png", dpi=140)
print("saved pg_tangle_profile.png")
