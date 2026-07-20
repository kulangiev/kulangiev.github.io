"""
doublet_charge_sector_test.py
=======================================================================
CORRECTED Test 2. The previous run (doublet_relative_sector_test.py)
used Dirichlet VALUE-pinned sources; its observed like-attraction is
the textbook fixed-potential artifact (verified independently on pure
Laplace: like-value spheres attract, opposite repel). Real solitons
conserve their relative NUMBER DeltaN = int(rho_1 - rho_2): they are
fixed-CHARGE sources, free to redistribute. This script implements the
charge ensemble via projected gradient descent.

PRE-REGISTERED (v2 -- do not bend after the run):
  A'. Single charged blob, kappa = 0: exterior tail exponent -> -1.0
      (Laplace kernel of the gapless relative sector; box-grounding
      steepens slightly -- fit window kept inside r < 16).
  B'. Pairs, kappa = 0: LIKE charges REPEL (E_int > 0), opposite
      ATTRACT, |E_int| ~ 1/d  => the relative sector mediates a
      charge-like force: a SECOND ELECTROMAGNETISM, not gravity;
      the exclusion map extends (lemma for the no-go line).
      LIKE-ATTRACT in THIS ensemble would be genuine: stop and report.
  C'. kappa > 0: screened tail, range vs xi_rel = 1/sqrt(2 kappa rho0).
  D'. Standing walls regardless of outcome: any kappa != 0 screens
      (gap<->sound-speed identity), and the charge is DeltaN, not
      energy -- the scale anomaly (E/N = e_n - b ln N) forbids
      equivalence-principle gravity from this sector, whatever B' says.

Numerics fixes vs v1: cosine lr decay 3e-3 -> 3e-5 (kills the Adam
noise floor that made E_vac drift), 6000 iters, E_vac sanity check,
separations kept <= 18 (boundary margin >= 23), like/opposite contrast
at identical geometry to cancel residual box effects.

Units: hbar = m = rho0 = 1, q = 1. Runtime ~15 min on a T4.
Figures: doublet_charge_tail.png, doublet_charge_force.png
=======================================================================
"""
import torch, time
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"device: {dev}" + (f" ({torch.cuda.get_device_name()})" if dev.type == "cuda" else ""))

N, L = 128, 64.0
dx = L / N
rho0, q = 1.0, 1.0
a_src = 3.0
DN = 20.0                          # conserved relative number per blob
KAPPA_A = 0.02
xi_pred = 1.0 / np.sqrt(2 * KAPPA_A * rho0)
SEPS = [10.0, 14.0, 18.0]
ITERS, LR0, LR1 = 6000, 3e-3, 3e-5
print(f"grid {N}^3, dx={dx}, a_src={a_src}, DeltaN={DN}, xi_pred={xi_pred:.2f}")

x = (torch.arange(N, device=dev, dtype=torch.float64) - N // 2) * dx
X, Y, Z = torch.meshgrid(x, x, x, indexing="ij")

def grad_e(a):
    gx = (torch.roll(a, -1, 0) - torch.roll(a, 1, 0)) / (2 * dx)
    gy = (torch.roll(a, -1, 1) - torch.roll(a, 1, 1)) / (2 * dx)
    gz = (torch.roll(a, -1, 2) - torch.roll(a, 1, 2)) / (2 * dx)
    return 0.5 * q * (gx**2 + gy**2 + gz**2)

def energy(a1, a2, kappa):
    r1, r2 = a1**2, a2**2
    e = grad_e(a1) + grad_e(a2) + 0.5 * (r1 + r2 - rho0)**2 + 0.5 * kappa * (r1 - r2)**2
    return e.sum() * dx**3

def region_masks(centers):
    return [((X - c[0])**2 + (Y - c[1])**2 + (Z - c[2])**2) < a_src**2 for c in centers]

def project_charges(a1, a2, masks, signs):
    """Enforce int_{V_i}(rho1-rho2) = sign_i * DN by a uniform shift of the
    relative density inside V_i at fixed total density (charge ensemble)."""
    with torch.no_grad():
        for m, s in zip(masks, signs):
            vol = m.sum().item() * dx**3
            Qi = ((a1**2 - a2**2)[m]).sum().item() * dx**3
            dphi = (s * DN - Qi) / vol                    # per-volume correction
            rt = (a1**2 + a2**2)[m]
            rr = torch.clamp((a1**2 - a2**2)[m] + dphi, min=-(rt - 1e-9), max=rt - 1e-9)
            a1.data[m] = torch.sqrt((rt + rr) / 2)
            a2.data[m] = torch.sqrt((rt - rr) / 2)

def relax(centers, signs, kappa, tag):
    a1 = torch.sqrt(torch.full_like(X, rho0 / 2)).requires_grad_(True)
    a2 = torch.sqrt(torch.full_like(X, rho0 / 2)).requires_grad_(True)
    masks = region_masks(centers)
    opt = torch.optim.Adam([a1, a2], lr=LR0)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=ITERS, eta_min=LR1)
    t0 = time.time()
    for it in range(ITERS):
        opt.zero_grad()
        E = energy(a1, a2, kappa)
        E.backward()
        for g in (a1.grad, a2.grad):
            g[0, :, :] = g[-1, :, :] = g[:, 0, :] = g[:, -1, :] = 0
            g[:, :, 0] = g[:, :, -1] = 0
        opt.step(); sched.step()
        with torch.no_grad():
            a1.clamp_(min=1e-6); a2.clamp_(min=1e-6)
        project_charges(a1, a2, masks, signs)
        if it % 1500 == 0:
            print(f"  [{tag}] iter {it:5d}  E={E.item():+.8f}  wall={time.time()-t0:.0f}s")
    return a1.detach(), a2.detach(), energy(a1.detach(), a2.detach(), kappa).item()

def radial_profile(f, rmax=26.0, nb=80):
    R = torch.sqrt(X**2 + Y**2 + Z**2)
    idx = torch.clamp((R / rmax * nb).long(), max=nb - 1)
    s = torch.zeros(nb, dtype=torch.float64, device=dev)
    c = torch.zeros(nb, dtype=torch.float64, device=dev)
    s.scatter_add_(0, idx.flatten(), f.flatten())
    c.scatter_add_(0, idx.flatten(), torch.ones_like(f.flatten()))
    return (np.arange(nb) + 0.5) * rmax / nb, (s / torch.clamp(c, min=1)).cpu().numpy()

# ---------------- A' + C': single-blob tails ----------------
a1, a2, E_single = relax([(0., 0., 0.)], [+1], 0.0, "single/k=0")
r, prof = radial_profile(a1**2 - a2**2)
m = (r > a_src + 2) & (r < 16) & (prof > 1e-12)
p_sym = np.polyfit(np.log(r[m]), np.log(prof[m]), 1)[0]
a1k, a2k, _ = relax([(0., 0., 0.)], [+1], KAPPA_A, "single/k>0")
rk, profk = radial_profile(a1k**2 - a2k**2)
mk = (rk > a_src + 2) & (rk < 15) & (np.abs(profk) > 1e-14)
kfit = -np.polyfit(rk[mk], np.log(np.abs(profk[mk]) * rk[mk]), 1)[0]
print("\n" + "=" * 60)
print(f"A'. kappa=0 tail exponent = {p_sym:+.3f}   (pre-registered: -1.0)")
print(f"C'. kappa>0 xi_fit = {1/kfit:.2f}  vs  xi_pred = {xi_pred:.2f}")

# ---------------- B': pair interactions, kappa = 0 ----------------
_, _, E_vac = relax([], [], 0.0, "ref/vacuum")
print(f"E_vac = {E_vac:+.2e}  (sanity: should be ~0; noise floor of the run)")
res = {"like": [], "opposite": []}
for d in SEPS:
    for lbl, s2 in (("like", +1), ("opposite", -1)):
        _, _, E2 = relax([(-d/2, 0., 0.), (+d/2, 0., 0.)], [+1, s2], 0.0,
                         f"pair/{lbl}/d={d}")
        res[lbl].append(E2 - 2 * E_single + E_vac)
        print(f"B'. d={d:5.1f}  {lbl:8s}: E_int = {res[lbl][-1]:+.6e}")
print("\nPRE-REGISTERED READOUT: like > 0 (repel), opposite < 0 (attract), |E|~1/d")
print("  => charge-like: a second electromagnetism; exclusion extends.")
print("  like < 0 here would be genuine: STOP AND REPORT.")
for lbl in res:
    pf = np.polyfit(np.log(SEPS), np.log(np.abs(res[lbl])), 1)[0]
    print(f"   {lbl:8s}: |E_int| ~ d^{pf:+.2f}   signs: "
          f"{['+' if e > 0 else '-' for e in res[lbl]]}")

fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
ax[0].loglog(r[m], prof[m], "o", ms=3, label=f"kappa=0 (slope {p_sym:+.2f})")
ax[0].loglog(r[m], prof[m][0] * (r[m] / r[m][0])**-1, "r--", label="1/r")
ax[0].semilogy(rk[mk], np.abs(profk[mk]), "s", ms=3, label="kappa>0")
ax[0].set_xlabel("r"); ax[0].set_ylabel(r"$\delta\rho_{rel}$"); ax[0].legend()
ax[0].set_title("Charge-ensemble tails")
for lbl, mk_ in (("like", "o"), ("opposite", "s")):
    ax[1].plot(SEPS, res[lbl], mk_ + "-", label=lbl)
ax[1].axhline(0, color="k", lw=0.5)
ax[1].set_xlabel("d"); ax[1].set_ylabel(r"$E_{int}$"); ax[1].legend()
ax[1].set_title("Fixed-charge pairs (sign = verdict)")
plt.tight_layout(); plt.savefig("doublet_charge_force.png", dpi=150)
plt.figure(figsize=(6, 4.5)); plt.loglog(r, np.abs(prof) + 1e-16)
plt.xlabel("r"); plt.ylabel(r"$|\delta\rho_{rel}|$")
plt.tight_layout(); plt.savefig("doublet_charge_tail.png", dpi=150)
print("saved doublet_charge_tail.png, doublet_charge_force.png")
