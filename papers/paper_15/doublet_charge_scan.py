"""
doublet_charge_scan.py
=======================================================================
Clean-box scan of the relative-sector (critical-demixing) interaction,
against the EXACT constrained-Laplace theory (pre-registered below):
   E_int(like, a,a,d)     = -75 A Q^2 / (8 pi a^4 (6d + 5a))
   E_int(opposite, a,a,d) = +75 A Q^2 / (8 pi a^4 (6d - 5a))
   mixed sizes: exact two-sphere solution (values hard-coded below).
Box enlarged to N=160, L=80 (margin >= 21 at d=30) to shrink the
grounded-boundary suppression seen at 128^3 (7% -> 24% with d there).

PRE-REGISTERED EXACT VALUES (A = q/(4 rho0) = 1/4, Q = 20 per blob):
  a=3 pairs:   d=10: like -0.04912 opp +0.08187
               d=16: like -0.03319 opp +0.04548
               d=24: like -0.02317 opp +0.02856
               d=30: like -0.01889 opp +0.02233
  size pairs (like, d=16): (2,2) -0.17595  (4,4) -0.01005  (2,4) -0.02831
  singles:     a=2: 0.9325   a=3: 0.1228   a=4: 0.0291
PASS: measured/exact -> 1 within a few % (box-residual), improving as d
      shrinks relative to box. CAVEAT (pre-registered): at a=2 the
      relative density reaches ~0.6-0.75 of saturation; (2,2) and (2,4)
      may deviate by genuine NONLINEARITY beyond the linear exact
      theory -- monitored via min(rho_2) printed per run.
Runtime: ~60-75 min on a T4 (15 relaxations at 160^3).
Figures: scan_dlaw.png, scan_sizes.png
=======================================================================
"""
import torch, time
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"device: {dev}" + (f" ({torch.cuda.get_device_name()})" if dev.type == "cuda" else ""))

N, L = 160, 80.0
dx = L / N
rho0, q = 1.0, 1.0
DN = 20.0
ITERS, LR0, LR1 = 5000, 3e-3, 3e-5
print(f"grid {N}^3, dx={dx}, DeltaN={DN}, iters={ITERS}")

PRED = {("pair", 3, 3, +1, 10): -0.04912, ("pair", 3, 3, -1, 10): +0.08187,
        ("pair", 3, 3, +1, 16): -0.03319, ("pair", 3, 3, -1, 16): +0.04548,
        ("pair", 3, 3, +1, 24): -0.02317, ("pair", 3, 3, -1, 24): +0.02856,
        ("pair", 3, 3, +1, 30): -0.01889, ("pair", 3, 3, -1, 30): +0.02233,
        ("pair", 2, 2, +1, 16): -0.17595, ("pair", 4, 4, +1, 16): -0.01005,
        ("pair", 2, 4, +1, 16): -0.02831}
PRED_S = {2: 0.9325, 3: 0.1228, 4: 0.0291}

x = (torch.arange(N, device=dev, dtype=torch.float64) - N // 2) * dx
X, Y, Z = torch.meshgrid(x, x, x, indexing="ij")

def grad_e(a):
    gx = (torch.roll(a, -1, 0) - torch.roll(a, 1, 0)) / (2 * dx)
    gy = (torch.roll(a, -1, 1) - torch.roll(a, 1, 1)) / (2 * dx)
    gz = (torch.roll(a, -1, 2) - torch.roll(a, 1, 2)) / (2 * dx)
    return 0.5 * q * (gx**2 + gy**2 + gz**2)

def energy(a1, a2):
    r1, r2 = a1**2, a2**2
    return (grad_e(a1) + grad_e(a2) + 0.5 * (r1 + r2 - rho0)**2).sum() * dx**3

def relax(blobs, tag):
    """blobs: list of (center_x, sign, radius)."""
    a1 = torch.sqrt(torch.full_like(X, rho0 / 2)).requires_grad_(True)
    a2 = torch.sqrt(torch.full_like(X, rho0 / 2)).requires_grad_(True)
    masks = [(((X - c)**2 + Y**2 + Z**2) < r**2, s) for (c, s, r) in blobs]
    opt = torch.optim.Adam([a1, a2], lr=LR0)
    sch = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=ITERS, eta_min=LR1)
    t0 = time.time()
    for it in range(ITERS):
        opt.zero_grad()
        E = energy(a1, a2); E.backward()
        for g in (a1.grad, a2.grad):
            g[0, :, :] = g[-1, :, :] = g[:, 0, :] = g[:, -1, :] = 0
            g[:, :, 0] = g[:, :, -1] = 0
        opt.step(); sch.step()
        with torch.no_grad():
            a1.clamp_(min=1e-6); a2.clamp_(min=1e-6)
            for m, s in masks:
                vol = m.sum().item() * dx**3
                Qi = ((a1**2 - a2**2)[m]).sum().item() * dx**3
                dphi = (s * DN - Qi) / vol
                rt = (a1**2 + a2**2)[m]
                rr = torch.clamp((a1**2 - a2**2)[m] + dphi,
                                 min=-(rt - 1e-9), max=rt - 1e-9)
                a1.data[m] = torch.sqrt((rt + rr) / 2)
                a2.data[m] = torch.sqrt((rt - rr) / 2)
        if it % 2500 == 0:
            print(f"  [{tag}] iter {it:5d}  E={E.item():+.7f}  wall={time.time()-t0:.0f}s")
    Ef = energy(a1.detach(), a2.detach()).item()
    r2min = (a2.detach()**2).min().item()
    print(f"  [{tag}] done  E={Ef:+.7f}  min(rho2)={r2min:.3f}  wall={time.time()-t0:.0f}s")
    return Ef

_ = None
E_vac = relax([], "vacuum")
print(f"E_vac = {E_vac:+.2e}")
E_s = {}
for a in (2, 3, 4):
    E_s[a] = relax([(0.0, +1, a)], f"single/a={a}") - E_vac
    print(f"single a={a}: E = {E_s[a]:+.5f}  exact {PRED_S[a]:+.5f}  "
          f"ratio {E_s[a]/PRED_S[a]:.3f}")

print("\n" + "=" * 70)
results = {}
for (kind, a1_, a2_, sgn, d) in PRED:
    tag = f"pair/({a1_},{a2_})/{'like' if sgn>0 else 'opp'}/d={d}"
    E2 = relax([(-d / 2, +1, a1_), (+d / 2, sgn, a2_)], tag)
    Ei = E2 - E_s[a1_] - E_s[a2_] - E_vac
    results[(a1_, a2_, sgn, d)] = Ei
    pr = PRED[(kind, a1_, a2_, sgn, d)]
    print(f">> ({a1_},{a2_}) {'like' if sgn>0 else 'opp '} d={d:2d}: "
          f"E_int = {Ei:+.5f}   exact = {pr:+.5f}   ratio = {Ei/pr:+.3f}")

print("\nPASS criterion (pre-registered): ratios -> 1.00 within a few percent;")
print("(2,2)/(2,4) may show nonlinear deviation (amplitude caveat).")

ds = [10, 16, 24, 30]
fig, ax = plt.subplots(figsize=(7, 5))
for sgn, lbl, mk in ((+1, "like", "o"), (-1, "opposite", "s")):
    meas = [results[(3, 3, sgn, d)] for d in ds]
    exact = [PRED[("pair", 3, 3, sgn, d)] for d in ds]
    ax.plot(ds, meas, mk, label=f"{lbl} (measured)")
    ax.plot(ds, exact, "--", label=f"{lbl} (exact)")
ax.axhline(0, color="k", lw=0.5); ax.set_xlabel("d"); ax.set_ylabel(r"$E_{int}$")
ax.legend(); ax.set_title("d-law vs exact constrained-Laplace theory (a=3)")
plt.tight_layout(); plt.savefig("scan_dlaw.png", dpi=150)

fig2, ax2 = plt.subplots(figsize=(6, 4.5))
pairs = [(2, 2), (2, 4), (4, 4)]
xs = np.arange(3)
ax2.bar(xs - 0.17, [results[(p[0], p[1], +1, 16)] for p in pairs], 0.34, label="measured")
ax2.bar(xs + 0.17, [PRED[("pair", p[0], p[1], +1, 16)] for p in pairs], 0.34, label="exact")
ax2.set_xticks(xs); ax2.set_xticklabels([str(p) for p in pairs])
ax2.set_ylabel(r"$E_{int}$ (like, d=16)"); ax2.legend()
ax2.set_title(r"size law: $s \propto \Delta N/a^2$")
plt.tight_layout(); plt.savefig("scan_sizes.png", dpi=150)
print("saved scan_dlaw.png, scan_sizes.png")
