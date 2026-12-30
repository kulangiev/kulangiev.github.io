"""
flow_channel_consistency_check.py

Does the flowing acoustic metric of Paper 1 give gamma = 1 in the logarithmic
superfluid itself, once the exact relativistic acoustic metric and the
Bernoulli density response are both kept?

Units: c = 1 is the speed in the d'Alembertian. Phase S = -E t + sigma(r),
flow speed v = sigma'/E, X = E^2 - sigma'^2 = E^2 (1 - v^2).
Phase perturbations of L = rho X - V(rho) obey d_mu (f^{mu nu} d_nu dS) = 0,
    f^{mu nu} = rho eta^{mu nu} + 2 (d rho/dX) d^mu S d^nu S,
    sqrt(-G) G^{mu nu} = f^{mu nu}     (D = 4: G^{-1} = f / sqrt|det f|).
Logarithmic potential: X = V'(rho)  =>  ln(rho/rho_inf) = (X - X_inf)/b, so
    drho/dX = rho/b.   Let s = E^2/b.   (b < 0 is the V'' < 0 branch.)
The profile v^2 = k/r is ASSUMED, as in Paper 1; its origin is not tested here.
"""
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq

s, v, q, rho, E, r, k, c = sp.symbols('s v q rho E r k c', real=True)


def acoustic_metric(rho_expr):
    """Covariant metric (t, radial, transverse, transverse), signature -+++."""
    eta_up = sp.diag(1, -1, -1, -1)
    dS_up = sp.Matrix([-E, -E * v, 0, 0])            # index raised with +---
    f = rho_expr * eta_up + 2 * rho_expr * s / E**2 * dS_up * dS_up.T
    det = sp.simplify(-f.det())
    return sp.simplify(-(f.inv())), det               # G_{mu nu} up to sqrt(det)


# ---------------------------------------------------------------- 1. geometry
print("1. Assumed metric: -dt^2 + (dr + v dt)^2 + r^2 dOmega^2, v^2 = k/r")
t, th, ph = sp.symbols('t theta phi')
R = sp.symbols('R', positive=True)
K = sp.symbols('K', positive=True)
V = sp.sqrt(K / R)
xs = [t, R, th, ph]
g = sp.Matrix([[-(1 - V**2), V, 0, 0], [V, 1, 0, 0],
               [0, 0, R**2, 0], [0, 0, 0, R**2 * sp.sin(th)**2]])
gi = sp.simplify(g.inv())
Gam = [[[sum(gi[a, d] * (sp.diff(g[d, b], xs[e]) + sp.diff(g[d, e], xs[b])
         - sp.diff(g[b, e], xs[d])) for d in range(4)) / 2
         for e in range(4)] for b in range(4)] for a in range(4)]
ric = [sp.simplify(sum(sp.diff(Gam[a][b][e], xs[a]) - sp.diff(Gam[a][b][a], xs[e])
       + sum(Gam[a][a][d] * Gam[d][b][e] - Gam[a][e][d] * Gam[d][b][a]
             for d in range(4)) for a in range(4)))
       for b in range(4) for e in range(b, 4)]
print("   Ricci tensor vanishes (Schwarzschild, gamma = 1):", all(x == 0 for x in ric))

# ------------------------------------------- 2. exact relativistic metric
M, det = acoustic_metric(rho)
G = sp.simplify(M * sp.sqrt(det))
cs2 = 1 / (1 + 2 * s)
print("\n2. Exact relativistic acoustic metric, sound speed c_s^2 = 1/(1+2s)")
uu = sp.Matrix([-1, v, 0, 0]) / sp.sqrt(1 - v**2)     # u_mu, signature -+++
sl = 2 * s * (1 - v**2)                               # local 2 X / b
form = sp.diag(-1, 1, 1, 1) + (1 - 1 / (1 + sl)) * uu * uu.T
ratio = [sp.simplify(M[i, j] * rho - form[i, j]) for i in range(4) for j in range(4)]
print("   equals (rho/c_s)[eta + (1 - c_s^2) u u]:", all(x == 0 for x in ratio))
print("   flow cross term g_tr/g_transverse =", sp.factor(M[0, 1] / M[2, 2]))
print("   at c_s = c (s = 0) the flow term is  ", (M[0, 1] / M[2, 2]).subs(s, 0))

# ------------------------------------------------------- 3. gamma(c_s)
def gamma_of(density_response):
    """Weak field, first order in q = v^2; metric normalised at infinity."""
    rh = sp.exp(-s * v**2) if density_response else sp.Integer(1)
    Mx, dt = acoustic_metric(rh)
    Gx = Mx * sp.sqrt(dt)
    gtt, gtr, grr, gT = Gx[0, 0], Gx[0, 1], Gx[1, 1], Gx[2, 2]
    A = -gtt                                   # after removing the cross term
    B = grr - gtr**2 / gtt
    first = lambda e: sp.simplify(sp.diff((e / e.subs(v, 0)).subs(v, sp.sqrt(q)), q).subs(q, 0))
    a1, b1, c1 = first(A), first(B), first(gT)
    # A = 1 + a1 q, B = 1 + b1 q, C = 1 + c1 q with q = k/r.
    # to isotropic radius r' = r(1 + d q): C - 2 d q = B with no first-order
    # change of the radial term (dr' = dr, since d q r is constant)
    U = -a1 / 2
    return sp.factor(sp.simplify(b1 / 2 / U)), (a1, b1, c1)


print("\n3. PPN gamma for v^2 proportional to 1/r (first order)")
res = {}
for name, flag in (("density held fixed by hand", False), ("Bernoulli density kept", True)):
    gam, coef = gamma_of(flag)
    res[flag] = coef
    gc = sp.factor(sp.simplify(gam.subs(s, (1 / c**2 - 1) / 2)))
    print(f"   {name:28s} gamma(c_s) = {gc}")
    print(f"   {'':28s} c_s->0: {sp.limit(gc, c, 0)},  c_s->c: {sp.limit(gc, c, 1)},"
          f"  gamma=1 at c_s = {[x for x in sp.solve(sp.Eq(gc, 1), c)]}")

# --------------------------------------- 4. independent check by ray tracing
def bend_raw(A, B, C, b):
    """Null deflection for -A dt^2 + B dr^2 + C r^2 dOmega^2, impact b."""
    h = lambda x: x * x * C(x) / A(x)
    r0 = brentq(lambda x: h(x) - b * b, 0.5 * b, 2 * b, xtol=1e-13 * b, rtol=1e-14)
    def f(y):                                   # r = r0/(1 - y^2)
        x = r0 / (1 - y * y)
        dx = 2 * r0 * y / (1 - y * y)**2
        return dx * np.sqrt(B(x) / C(x)) / x / np.sqrt(h(x) / b**2 - 1)
    return 2 * quad(f, 1e-7, 1 - 1e-9, limit=400, epsabs=1e-13, epsrel=1e-11)[0] - np.pi


one = lambda x: 1.0


def deflection(A, B, C, b):
    """Subtract the flat-space value to cancel the end-point cut-off error."""
    return bend_raw(A, B, C, b) - bend_raw(one, one, one, b)


print("\n4. Ray tracing: deflection / (4 M/b), M read from the g_tt potential; GR = 1")
b0, kk = 1.0, 2e-4
A = lambda x: 1 - kk / x
print(f"   Schwarzschild control                      {deflection(A, lambda x: 1/(1-kk/x), lambda x: 1.0, b0)/(2*kk/b0):+.4f}")
for cs in (0.05, 0.5, 0.9, 0.99):
    sv = (1 / cs**2 - 1) / 2
    for flag, lab in ((False, "density fixed "), (True, "Bernoulli kept")):
        a1, b1, c1 = [float(x.subs(s, sv)) for x in res[flag]]
        kx = kk * cs**2
        d = deflection(lambda x: 1 + a1*kx/x, lambda x: 1 + b1*kx/x, lambda x: 1 + c1*kx/x, b0)
        Mass = -a1 * kx / 2
        gpred = b1 / 2 / (-a1 / 2)
        print(f"   c_s = {cs:4.2f} c, {lab}  ray {d/(4*Mass/b0):+.4f}   from gamma (1+gamma)/2 = {(1+gpred)/2:+.4f}")

# ------------------- 5. Paper 1/2 bookkeeping: assumed PG plus eps = -2U
al, eps, U0 = sp.symbols('alpha epsilon U')
two_U = 2 * U0 - (1 + al) * eps
two_gU = 2 * U0 + (1 - al) * eps
gm = two_gU / two_U
print("\n5. Papers' own formulas: PG flow plus density term, alpha = -1")
print("   density uniform (eps = 0):   gamma =", sp.simplify(gm.subs({al: -1, eps: 0})))
print("   Paper 2 depletion eps = -2U: gamma =", sp.simplify(gm.subs({al: -1, eps: -2 * U0})))
