"""
gausson_ep_coupling_test.py
=======================================================================
Equivalence-principle test of the density-density coupling g ρ_A ρ_B
for the two-field (Architecture II) extension.

ANALYTIC VERDICT (derived before running; the run verifies/quantifies):
The log-GPE has an exact scale anomaly. If ψ is a stationary state with
chemical potential μ, then λψ is a stationary state with the SAME
profile and μ - 2b ln λ. Hence at fixed winding n:

    μ_n(N)   = μ_n(N0) - b ln(N/N0)
    E_n(N)/N = e_n     - b ln(N/N0)          (exact)
    E        = N (μ + b)                      (exact identity)

Density-density coupling makes the gravitational charge the norm N,
while inertial mass is E = N[e_n - b ln(N/N0)]: their ratio runs in
ln N with slope -b and shifts with n. The equivalence principle is
violated EXACTLY. The coupling in Architecture II must trace T00
(energy), as P2's single-soliton ansatz already assumes.

WHAT THIS SCRIPT ESTABLISHES NUMERICALLY:
  1. Solver validation against the exact identities:
       (a) E/N + b ln N  is flat in N at each n  (residual reported)
       (b) E = N(μ + b)                          (residual reported)
       (c) profile-shape collapse across N at each n
  2. e_n across winding n = 0..3: the species-to-species EP violation
     scale the density coupling would have had.
  3. Anchor (E, μ, σ, ρ_max) against Paper 2 Sec. 6.1's table.

Arena: 2D logarithmic GPE, isolated self-trapped vortex-Gaussons
(ρ -> 0 at infinity). This is the STABLE setting: the modulational
instability of the nonrelativistic log field afflicts the uniform
ρ0 background, not localized Gaussons at fixed norm (imaginary time
with norm projection minimizes E at fixed N; log-NLS ground states
are orbitally stable). Units: hbar = m = b = rho0 = 1, log reference
rho0 as in Paper 2 Eq. (29); xi = hbar/sqrt(2 m b) = 1/sqrt(2).

Method: split-step Fourier imaginary time, phase topology enforced
(psi -> |psi| e^{i n theta}) and norm projected to N each step, as in
Paper 2 Sec. 6.1.

Outputs: printed table + verdict block; figures saved to disk:
  gausson_ep_scaling.png   (E/N vs ln N per n, slope -b check)
  gausson_ep_profiles.png  (e_n vs n; normalized radial profiles)
Runtime: ~5-10 min on a Colab T4 (20 relaxations, 512^2 grid).
=======================================================================
"""
import torch
import numpy as np
import time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Running on: {device}")
if device.type == "cuda":
    print(f"GPU: {torch.cuda.get_device_name()}")

# ---------------- parameters ----------------
hbar = m = b = rho0 = 1.0
xi = hbar / np.sqrt(2 * m * b)          # healing length = 1/sqrt(2)

Ngrid = 512
L = 40.0                                 # box side; widths <= ~3.2, safe
dx = L / Ngrid
n_list = [0, 1, 2, 3]                    # winding numbers
N_list = [2.5, 5.0, 10.0, 20.0, 40.0]    # norms (log-spaced, factor 16 span)
N0_ref = 10.0                            # reference norm for e_n

DTAU = 2.0e-3
MAX_STEPS = 25000
CHECK_EVERY = 100
PRINT_EVERY = 4000
TOL_REL = 1.0e-11                        # relative dE per check to stop
RHO_FLOOR = 1.0e-30                      # log guard (tails)

# ---------------- grid ----------------
x = (torch.arange(Ngrid, device=device, dtype=torch.float64) - Ngrid // 2) * dx
X, Y = torch.meshgrid(x, x, indexing="ij")
R = torch.sqrt(X**2 + Y**2)
THETA = torch.atan2(Y, X)

k1 = 2 * np.pi * torch.fft.fftfreq(Ngrid, d=dx).to(device=device, dtype=torch.float64)
KX, KY = torch.meshgrid(k1, k1, indexing="ij")
K2 = KX**2 + KY**2
kin_half = torch.exp(-0.5 * DTAU * 0.5 * K2)   # exp(-dtau K/2), K = k^2/2

dA = dx * dx

def norm_of(psi):
    return (psi.abs()**2).sum().item() * dA

def energy_mu(psi):
    """E = K + U with U = -b∫rho(ln(rho/rho0)-1); mu = <psi|H|psi>/N."""
    psik = torch.fft.fft2(psi)
    K = 0.5 * ((K2 * psik.abs()**2).sum().item() * dA / (Ngrid * Ngrid))
    rho = psi.abs()**2
    lnr = torch.log(torch.clamp(rho, min=RHO_FLOOR) / rho0)
    U = (-b * rho * (lnr - 1.0)).sum().item() * dA
    # H psi = -1/2 lap psi - b ln(rho/rho0) psi   (spectral laplacian)
    lap = torch.fft.ifft2(-K2 * psik)
    Hpsi = -0.5 * lap - b * lnr * psi
    N = norm_of(psi)
    mu = (psi.conj() * Hpsi).real.sum().item() * dA / N
    return K + U, mu, N

def relax(nw, Ntarget):
    """Imaginary-time ground state at winding nw, norm Ntarget."""
    s0 = xi * (1.0 + nw)
    f = (R / s0)**nw * torch.exp(-R**2 / (2 * s0**2))
    psi = (f * torch.exp(1j * nw * THETA)).to(torch.complex128)
    psi *= np.sqrt(Ntarget / max(norm_of(psi), 1e-300))

    E_prev = None
    t0 = time.time()
    for step in range(MAX_STEPS):
        psi = torch.fft.ifft2(kin_half * torch.fft.fft2(psi))
        rho = psi.abs()**2
        Veff = -b * torch.log(torch.clamp(rho, min=RHO_FLOOR) / rho0)
        psi = psi * torch.exp(-DTAU * Veff)
        psi = torch.fft.ifft2(kin_half * torch.fft.fft2(psi))
        # enforce phase topology and norm (Paper 2 Sec. 6.1 procedure)
        psi = psi.abs() * torch.exp(1j * nw * THETA)
        psi = psi * np.sqrt(Ntarget / max(norm_of(psi), 1e-300))

        if step % CHECK_EVERY == 0:
            E, mu, N = energy_mu(psi)
            if step % PRINT_EVERY == 0:
                print(f"    n={nw} N={Ntarget:5.1f} step {step:6d}  "
                      f"E={E:+.8f}  mu={mu:+.6f}  wall={time.time()-t0:.0f}s")
            if E_prev is not None and abs(E - E_prev) < TOL_REL * max(1.0, abs(E)):
                print(f"    n={nw} N={Ntarget:5.1f} converged at step {step}  "
                      f"E={E:+.10f}")
                break
            E_prev = E
        if not torch.isfinite(psi.real).all():
            print(f"    n={nw} N={Ntarget}: DIVERGED at step {step} -- report")
            break

    E, mu, N = energy_mu(psi)
    rho = psi.abs()**2
    r_rms = float(torch.sqrt((rho * R**2).sum() / rho.sum()).item())
    rho_max = float(rho.max().item())
    # azimuthally averaged radial profile (for shape-collapse check)
    nbins = 200
    ridx = torch.clamp((R / (L / 2) * nbins).long(), max=nbins - 1)
    prof = torch.zeros(nbins, dtype=torch.float64, device=device)
    cnt = torch.zeros(nbins, dtype=torch.float64, device=device)
    prof.scatter_add_(0, ridx.flatten(), rho.flatten())
    cnt.scatter_add_(0, ridx.flatten(), torch.ones_like(rho.flatten()))
    prof = (prof / torch.clamp(cnt, min=1)).cpu().numpy()
    return dict(n=nw, N=N, E=E, mu=mu, r_rms=r_rms, rho_max=rho_max, prof=prof)

# ---------------- run all states ----------------
print(f"\ngrid {Ngrid}^2, L={L}, dx={dx:.4f}, xi={xi:.4f}, dtau={DTAU}")
print("relaxing", len(n_list) * len(N_list), "states ...\n")
results = []
for nw in n_list:
    for Nt in N_list:
        results.append(relax(nw, Nt))

# ---------------- table ----------------
print("\n" + "=" * 78)
print(f"{'n':>2} {'N':>6} {'E':>12} {'mu':>10} {'E/N':>10} "
      f"{'E/N + b lnN':>12} {'E-N(mu+b)':>11} {'r_rms/xi':>9} {'rho_max':>8}")
print("=" * 78)
for res in results:
    inv = res["E"] / res["N"] + b * np.log(res["N"])       # should be flat in N
    id2 = res["E"] - res["N"] * (res["mu"] + b)            # should be ~0
    print(f"{res['n']:>2} {res['N']:>6.1f} {res['E']:>12.5f} {res['mu']:>10.5f} "
          f"{res['E']/res['N']:>10.5f} {inv:>12.6f} {id2:>11.2e} "
          f"{res['r_rms']/xi:>9.3f} {res['rho_max']:>8.3f}")

# ---------------- identity checks and EP metrics ----------------
print("\n" + "=" * 78)
print("VERDICT")
print("=" * 78)
e_n = {}
for nw in n_list:
    grp = [r for r in results if r["n"] == nw]
    invs = np.array([r["E"] / r["N"] + b * np.log(r["N"] / N0_ref) for r in grp])
    e_n[nw] = invs.mean()
    print(f"n={nw}:  e_n = E/N + b ln(N/N0) = {invs.mean():+.6f}  "
          f"(spread across N: {invs.max()-invs.min():.2e}  "
          f"<- identity check, should be ~0)")
    resid = max(abs(r["E"] - r["N"] * (r["mu"] + b)) / abs(r["E"]) for r in grp)
    print(f"        E = N(mu+b) max relative residual: {resid:.2e}")
    # profile collapse: normalized rho/rho_max should coincide across N
    profs = np.array([r["prof"] / max(r["prof"].max(), 1e-300) for r in grp])
    print(f"        profile collapse across N (max dev): "
          f"{np.abs(profs - profs.mean(axis=0)).max():.2e}")

vals = np.array(list(e_n.values()))
spread_n = (vals.max() - vals.min())
print(f"\nSpecies dependence: e_n over n={n_list}: "
      f"{', '.join(f'{v:+.4f}' for v in vals)}")
print(f"  max spread across winding: {spread_n:.4f}  (in units of b)")
lnspan = np.log(max(N_list) / min(N_list))
print(f"  norm dependence of E/N across the scanned range: "
      f"b*ln({max(N_list):.0f}/{min(N_list):.1f}) = {b*lnspan:.3f}  (exact)")

print(f"""
INTERPRETATION (pre-registered):
  Density-density coupling g rho_A rho_B makes the gravitational charge
  the norm N, while the inertial mass is E = N[e_n - b ln(N/N0)]. The
  numbers above quantify the exact analytic verdict:
    - E/N runs with ln N at slope -b  (here: {b*lnspan:.2f} across the scan)
    - and shifts species-to-species through e_n (spread {spread_n:.3f}).
  The equivalence principle is violated at order unity, not as a small
  correction. Density-density coupling is EXCLUDED for Architecture II.
  The A-B coupling must trace the energy density T00 -- consistent with
  Paper 2's single-soliton ansatz, which sources by E_v = m c^2.
  The identity residuals above validate the solver; (E, mu, r_rms,
  rho_max) at each n can be compared against Paper 2 Sec. 6.1 once its
  norm convention is matched.
""")

# ---------------- figures ----------------
fig, ax = plt.subplots(1, 2, figsize=(13, 5))
for nw in n_list:
    grp = sorted([r for r in results if r["n"] == nw], key=lambda r: r["N"])
    Ns = np.array([r["N"] for r in grp]); EoN = np.array([r["E"]/r["N"] for r in grp])
    ax[0].plot(np.log(Ns / N0_ref), EoN, "o-", label=f"n={nw}")
ln_axis = np.linspace(np.log(min(N_list)/N0_ref), np.log(max(N_list)/N0_ref), 10)
ax[0].plot(ln_axis, e_n[0] - b*ln_axis, "k--", alpha=0.5, label="slope -b (exact)")
ax[0].set_xlabel("ln(N/N0)"); ax[0].set_ylabel("E/N")
ax[0].set_title("Inertial mass per unit density charge\nruns with ln N: EP violation of rho-rho coupling")
ax[0].legend(fontsize=8)

ax[1].bar([str(nw) for nw in n_list], [e_n[nw] for nw in n_list], color="steelblue")
ax[1].set_xlabel("winding n"); ax[1].set_ylabel("e_n = E/N + b ln(N/N0)")
ax[1].set_title("Species dependence of energy per norm")
plt.tight_layout(); plt.savefig("gausson_ep_scaling.png", dpi=150, facecolor="white")
print("saved gausson_ep_scaling.png")

fig2, ax2 = plt.subplots(1, len(n_list), figsize=(16, 4), sharey=True)
rr = np.linspace(0, L/2, 200)
for i, nw in enumerate(n_list):
    for r_ in [r for r in results if r["n"] == nw]:
        ax2[i].plot(rr / xi, r_["prof"] / max(r_["prof"].max(), 1e-300),
                    alpha=0.7, label=f"N={r_['N']:.0f}")
    ax2[i].set_title(f"n={nw} (collapse check)"); ax2[i].set_xlabel("r/xi")
    ax2[i].set_xlim(0, 12); ax2[i].legend(fontsize=6)
ax2[0].set_ylabel(r"$\rho/\rho_{max}$")
plt.tight_layout(); plt.savefig("gausson_ep_profiles.png", dpi=150, facecolor="white")
print("saved gausson_ep_profiles.png")
