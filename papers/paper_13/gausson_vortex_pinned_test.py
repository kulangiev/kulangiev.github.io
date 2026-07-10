"""
gausson_vortex_pinned_test.py
=======================================================================
Fix for the vortex-escape artifact of gausson_ep_coupling_test.py: the
2D run pinned only the PHASE singularity, so for n >= 1 the minimizer
was an n=0 Gausson displaced from the pinned singularity (confirmed:
rho_max identical across n; r_rms matching the displaced-blob estimate
d = n/sqrt(2*(e_n - e_0))). Here azimuthal symmetry is STRUCTURAL:
1D radial log-GPE with the exact centrifugal term n^2/(2r^2), so the
density cannot escape. All 20 states (n = 0..3 x five norms) relax in
one batched tensor.

PRE-REGISTERED PREDICTIONS (computed from Paper 2 Sec. 6.1's published
(E, mu) via the exact scale-anomaly map, BEFORE this solver runs):
    N_P2 = E_P2/(mu_P2 + b),   e_n = (mu_P2 + b) + b ln(N_P2/N0)
    P2 table: (10.14, 0.614), (12.60, 2.363), (11.68, 3.287), (10.55, 3.907)
    =>  e_n(predicted) = 1.1490, 2.3805, 2.9868, 3.3697   (N0 = 10)
Agreement = independent cross-validation of P2 Sec. 6.1 (two solvers,
different norm conventions, connected only by the exact anomaly).
Disagreement = convergence problem in one of the two tables; report it.

Also re-verified: the exact identities E/N + b ln N = const(n) and
E = N(mu + b), and the true species spread e_3 - e_0 (the EP-violation
scale of the excluded density-density coupling between real vortex
species; expected ~2.2, an order of magnitude above the 0.144 artifact).

Units: hbar = m = b = rho0 = 1; xi = 1/sqrt(2); 2D polar geometry.
Method: imaginary time, kinetic explicit / potential+centrifugal
diagonally implicit, norm projected each step.
Runtime: ~1-2 min on a T4 (also fine on CPU, a few min). Figures saved.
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
b = 1.0; rho0 = 1.0
xi = 1.0 / np.sqrt(2.0)
n_list = [0, 1, 2, 3]
N_list = [2.5, 5.0, 10.0, 20.0, 40.0]
N0_ref = 10.0

r_max, Nr = 30.0, 1500
dr = r_max / Nr
DTAU = 2.0e-4
MAX_STEPS = 400000
CHECK_EVERY = 500
PRINT_EVERY = 20000
TOL_REL = 1.0e-13
RHO_FLOOR = 1.0e-60

# P2 Sec. 6.1 published (E, mu) and rho_max, for the pre-registered map
P2 = {0: (10.14, 0.614, 3.90), 1: (12.60, 2.363, 0.43),
      2: (11.68, 3.287, 0.17), 3: (10.55, 3.907, 0.10)}
print("\nPre-registered e_n predictions from P2 via the anomaly map:")
pred = {}
for nw, (E2, mu2, _) in P2.items():
    N2 = E2 / (mu2 + b)
    pred[nw] = (mu2 + b) + b * np.log(N2 / N0_ref)
    print(f"  n={nw}: N_P2={N2:6.3f}  e_n(pred)={pred[nw]:.4f}")

# ---------------- batched grid ----------------
S = len(n_list) * len(N_list)                     # 20 states
r = (torch.arange(Nr, dtype=torch.float64, device=device) + 0.5) * dr
nv = torch.tensor([nw for nw in n_list for _ in N_list],
                  dtype=torch.float64, device=device).view(S, 1)
Nt = torch.tensor([Nn for _ in n_list for Nn in N_list],
                  dtype=torch.float64, device=device).view(S, 1)
parity = torch.where(nv.long() % 2 == 0, 1.0, -1.0)   # inner ghost sign

def norms(f):
    return 2 * np.pi * (f**2 * r).sum(dim=1, keepdim=True) * dr

def pad(f):
    """ghosts: inner parity reflection, outer Dirichlet 0."""
    inner = parity * f[:, :1]
    outer = torch.zeros_like(f[:, :1])
    return torch.cat([inner, f, outer], dim=1)

def lap_and_grad(f):
    fp = pad(f)
    d2 = (fp[:, 2:] - 2 * fp[:, 1:-1] + fp[:, :-2]) / dr**2
    d1 = (fp[:, 2:] - fp[:, :-2]) / (2 * dr)
    return d2 + d1 / r, d1

def energies(f):
    lap, d1 = lap_and_grad(f)
    rho = f**2
    lnr = torch.log(torch.clamp(rho, min=RHO_FLOOR) / rho0)
    K = 2 * np.pi * (0.5 * (d1**2 + nv**2 * f**2 / r**2) * r).sum(1, keepdim=True) * dr
    U = 2 * np.pi * (-b * rho * (lnr - 1.0) * r).sum(1, keepdim=True) * dr
    Hf = -0.5 * lap + (nv**2 / (2 * r**2)) * f - b * lnr * f
    mu = 2 * np.pi * (f * Hf * r).sum(1, keepdim=True) * dr / norms(f)
    return (K + U), mu

# ---------------- initialize and relax ----------------
s0 = xi * (1.0 + 0.5 * nv)
f = (r / s0)**nv * torch.exp(-r**2 / (2 * s0**2))
f = f * torch.sqrt(Nt / norms(f))

print(f"\ngrid Nr={Nr}, dr={dr:.4f}, dtau={DTAU}, batch={S} states\n")
E_prev = None
t0 = time.time()
for step in range(MAX_STEPS):
    lap, _ = lap_and_grad(f)
    rho = f**2
    V = nv**2 / (2 * r**2) - b * torch.log(torch.clamp(rho, min=RHO_FLOOR) / rho0)
    f = (f + DTAU * 0.5 * lap) / (1.0 + DTAU * V)
    f = torch.clamp(f, min=0.0)
    f = f * torch.sqrt(Nt / norms(f))

    if step % CHECK_EVERY == 0:
        E, mu = energies(f)
        if step % PRINT_EVERY == 0:
            i = int(torch.argmax(torch.abs(E)).item())
            print(f"  step {step:7d}  E[n=3,N=40]={E[-1].item():+.8f}  "
                  f"E[n=0,N=10]={E[2].item():+.8f}  wall={time.time()-t0:.0f}s")
        if E_prev is not None:
            rel = (torch.abs(E - E_prev) / torch.clamp(torch.abs(E), min=1.0)).max().item()
            if rel < TOL_REL:
                print(f"  ALL states converged at step {step} (max rel dE = {rel:.1e})")
                break
        E_prev = E.clone()
    if not torch.isfinite(f).all():
        print(f"  DIVERGED at step {step} -- report"); break

E, mu = energies(f)
rho = f**2
r_rms = torch.sqrt((rho * r**3).sum(1, keepdim=True) /
                   (rho * r).sum(1, keepdim=True))
rho_max = rho.max(dim=1, keepdim=True).values

# ---------------- table ----------------
En = E.cpu().numpy().ravel(); mun = mu.cpu().numpy().ravel()
Nn = Nt.cpu().numpy().ravel(); nn = nv.cpu().numpy().ravel().astype(int)
rr = r_rms.cpu().numpy().ravel() / xi; rm = rho_max.cpu().numpy().ravel()

print("\n" + "=" * 80)
print(f"{'n':>2} {'N':>6} {'E':>12} {'mu':>10} {'E/N':>9} "
      f"{'e_n=E/N+b ln(N/N0)':>19} {'E-N(mu+b)':>11} {'r_rms/xi':>9} {'rho_max':>8}")
print("=" * 80)
for i in range(S):
    e_i = En[i]/Nn[i] + b*np.log(Nn[i]/N0_ref)
    print(f"{nn[i]:>2} {Nn[i]:>6.1f} {En[i]:>12.5f} {mun[i]:>10.5f} "
          f"{En[i]/Nn[i]:>9.5f} {e_i:>19.6f} "
          f"{En[i]-Nn[i]*(mun[i]+b):>11.2e} {rr[i]:>9.3f} {rm[i]:>8.3f}")

# ---------------- verdict ----------------
print("\n" + "=" * 80)
print("VERDICT")
print("=" * 80)
e_meas = {}
for nw in n_list:
    idx = [i for i in range(S) if nn[i] == nw]
    es = np.array([En[i]/Nn[i] + b*np.log(Nn[i]/N0_ref) for i in idx])
    e_meas[nw] = es.mean()
    n2 = P2[nw][0] / (P2[nw][1] + b)
    rho_max_at_P2 = rm[idx[2]] * n2 / N0_ref     # anomaly: rho_max ∝ N
    print(f"n={nw}: e_n = {es.mean():+.5f}  (spread across N: {es.max()-es.min():.1e})"
          f"   P2-predicted: {pred[nw]:+.5f}   diff: {es.mean()-pred[nw]:+.1e}")
    print(f"       rho_max at P2 norm (predicted): {rho_max_at_P2:6.3f}"
          f"   P2 published: {P2[nw][2]:.2f}")
spread = e_meas[3] - e_meas[0]
print(f"\nTrue species spread e_3 - e_0 = {spread:.4f} (in units of b)")
print(f"""
READING:
  * e_n vs P2-predicted agreement at <1e-3 => independent cross-validation
    of Paper 2 Sec. 6.1 through the exact anomaly map. Larger deviation =>
    one of the two tables is unconverged; report which direction.
  * The species spread {spread:.2f} is the TRUE EP-violation scale of the
    (already excluded) density-density coupling between real vortex
    species -- replacing the 0.144 artifact number. Order unity, as the
    scale anomaly requires. Coupling must trace T00 (unchanged verdict).
""")

# ---------------- figures ----------------
fig, ax = plt.subplots(1, 2, figsize=(13, 5))
xs = np.arange(len(n_list))
ax[0].bar(xs - 0.18, [e_meas[nw] for nw in n_list], width=0.36, label="this solver")
ax[0].bar(xs + 0.18, [pred[nw] for nw in n_list], width=0.36, label="P2 via anomaly map")
ax[0].set_xticks(xs); ax[0].set_xticklabels([f"n={nw}" for nw in n_list])
ax[0].set_ylabel("e_n"); ax[0].set_title("Energy per norm: measured vs P2-derived")
ax[0].legend()
rn = r.cpu().numpy()
for nw in n_list:
    i = [j for j in range(S) if nn[j] == nw][2]   # N = 10 state
    prof = (f[i]**2).cpu().numpy()
    ax[1].plot(rn / xi, prof / prof.max(), label=f"n={nw}")
ax[1].set_xlim(0, 14); ax[1].set_xlabel("r/xi"); ax[1].set_ylabel(r"$\rho/\rho_{max}$")
ax[1].set_title("Converged vortex-Gausson profiles (N=10)")
ax[1].legend()
plt.tight_layout()
plt.savefig("gausson_pinned_results.png", dpi=150, facecolor="white")
print("saved gausson_pinned_results.png")
