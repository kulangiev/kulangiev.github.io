"""
doublet_linear_reference.py
=======================================================================
Linear reference for doublet_charge_scan.py: the EXACT same grid
(160^3, dx=0.5), same spherical masks, same grounded boundary, same
projection and optimizer schedule -- but minimizing the pure quadratic
theory  E = (A/2) int (grad phi)^2,  A = q/(4 rho0) = 1/4, with the
same integral constraints int_{V_i} phi = +/- DeltaN.

Purpose: the ratio  E_doublet / E_linear  on identical grids cancels
mask-discretization and box-image systematics EXACTLY, isolating the
only remaining physics: saturation nonlinearity of the doublet.

PRE-REGISTERED:
  * all a=3 and a=4 configurations (singles and pairs, every d):
        E_doublet / E_linear = 1.00 +/- 0.02
  * a=2 configurations: ratio != 1 is the direct MEASUREMENT of
    saturation nonlinearity (the doublet's density ceiling |phi| < rho0,
    which the linear theory does not know about); expected large for
    (2,2), and the (2,4) agreement of the previous run is expected to
    be revealed as accidental.
  * E_linear / E_exact per configuration shows the pure grid+box
    systematic; it should reproduce the deviation pattern of the
    doublet run (singles ~ +18%, large-d suppression growing with d).

The measured doublet values from the previous run (T4 log, 160^3) are
hard-coded below; the script prints the full three-way table.
Runtime: ~15-20 min on a T4 (14 linear relaxations, fast convergence).
=======================================================================
"""
import torch, time
import numpy as np

dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"device: {dev}" + (f" ({torch.cuda.get_device_name()})" if dev.type == "cuda" else ""))

N, L = 160, 80.0
dx = L / N
A = 0.25
DN = 20.0
ITERS, LR0, LR1 = 2500, 3e-3, 3e-5

# measured doublet results from the previous 160^3 run (user log)
DOUBLET_S = {2: 3.36233, 3: 0.14539, 4: 0.03401}
DOUBLET_P = {(3, 3, +1, 10): -0.05387, (3, 3, -1, 10): +0.08682,
             (3, 3, +1, 16): -0.03072, (3, 3, -1, 16): +0.04060,
             (3, 3, +1, 24): -0.01558, (3, 3, -1, 24): +0.02086,
             (3, 3, +1, 30): -0.00866, (3, 3, -1, 30): +0.01477,
             (2, 2, +1, 16): -2.98092, (4, 4, +1, 16): -0.00900,
             (2, 4, +1, 16): -0.02964}
EXACT_S = {2: 0.9325, 3: 0.1228, 4: 0.0291}
EXACT_P = {(3, 3, +1, 10): -0.04912, (3, 3, -1, 10): +0.08187,
           (3, 3, +1, 16): -0.03319, (3, 3, -1, 16): +0.04548,
           (3, 3, +1, 24): -0.02317, (3, 3, -1, 24): +0.02856,
           (3, 3, +1, 30): -0.01889, (3, 3, -1, 30): +0.02233,
           (2, 2, +1, 16): -0.17595, (4, 4, +1, 16): -0.01005,
           (2, 4, +1, 16): -0.02831}

x = (torch.arange(N, device=dev, dtype=torch.float64) - N // 2) * dx
X, Y, Z = torch.meshgrid(x, x, x, indexing="ij")

def energy(phi):
    gx = (torch.roll(phi, -1, 0) - torch.roll(phi, 1, 0)) / (2 * dx)
    gy = (torch.roll(phi, -1, 1) - torch.roll(phi, 1, 1)) / (2 * dx)
    gz = (torch.roll(phi, -1, 2) - torch.roll(phi, 1, 2)) / (2 * dx)
    return 0.5 * A * (gx**2 + gy**2 + gz**2).sum() * dx**3

def relax(blobs, tag):
    phi = torch.zeros_like(X).requires_grad_(True)
    masks = [(((X - c)**2 + Y**2 + Z**2) < r**2, s) for (c, s, r) in blobs]
    opt = torch.optim.Adam([phi], lr=LR0)
    sch = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=ITERS, eta_min=LR1)
    t0 = time.time()
    for it in range(ITERS):
        opt.zero_grad()
        E = energy(phi); E.backward()
        g = phi.grad
        g[0, :, :] = g[-1, :, :] = g[:, 0, :] = g[:, -1, :] = 0
        g[:, :, 0] = g[:, :, -1] = 0
        opt.step(); sch.step()
        with torch.no_grad():
            for m, s in masks:
                vol = m.sum().item() * dx**3
                Qi = phi[m].sum().item() * dx**3
                phi.data[m] += (s * DN - Qi) / vol
    Ef = energy(phi.detach()).item()
    print(f"  [{tag}] E = {Ef:+.6f}   wall = {time.time()-t0:.0f}s")
    return Ef

E_lin_s = {}
for a in (2, 3, 4):
    E_lin_s[a] = relax([(0.0, +1, a)], f"lin/single/a={a}")

print("\n" + "=" * 78)
print("SINGLES:   a | E_linear | E_exact | lin/exact (grid+box) | E_doublet | dbl/lin")
for a in (2, 3, 4):
    print(f"  a={a}:  {E_lin_s[a]:+.5f}  {EXACT_S[a]:+.5f}  {E_lin_s[a]/EXACT_S[a]:6.3f}"
          f"        {DOUBLET_S[a]:+.5f}  {DOUBLET_S[a]/E_lin_s[a]:6.3f}")

print("\n" + "=" * 78)
print("PAIRS: three-way comparison (pre-registered: dbl/lin = 1.00+/-0.02 for a>=3)")
for key in EXACT_P:
    a1, a2, sgn, d = key
    tag = f"lin/pair/({a1},{a2})/{'like' if sgn>0 else 'opp'}/d={d}"
    E2 = relax([(-d / 2, +1, a1), (+d / 2, sgn, a2)], tag)
    Ei_lin = E2 - E_lin_s[a1] - E_lin_s[a2]
    dbl = DOUBLET_P[key]; ex = EXACT_P[key]
    print(f">> ({a1},{a2}) {'like' if sgn>0 else 'opp '} d={d:2d}: "
          f"lin {Ei_lin:+.5f}  exact {ex:+.5f}  lin/ex {Ei_lin/ex:+.3f}   "
          f"dbl {dbl:+.5f}  DBL/LIN = {dbl/Ei_lin:+.3f}")

print("\nREADOUT: DBL/LIN column is the verdict. 1.00 for a>=3 at every d")
print("=> the doublet exactly realizes constrained-Laplace theory, all")
print("systematics divided out. a=2 rows quantify saturation nonlinearity.")
