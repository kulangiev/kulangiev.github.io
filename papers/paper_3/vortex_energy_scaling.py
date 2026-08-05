"""
vortex_energy_scaling.py

Decides the soliton-mass scaling m(rho_bar) for the relativistic log-KG
vortex-Gausson, and runs the H0-inference pipeline for a local vacuum
density perturbation delta.

RESULTS (July 2026):
  1. SYMBOLIC: grand-canonical defect energy E - omega*DeltaQ collapses to
         b * rho_bar * (u^2 - 1 - 2 u^2 ln u),
     all ln(rho_bar/rho_0) terms cancel  ->  E_GC ∝ rho_bar EXACTLY.
     Canonical fixed-volume T00 keeps explicit ln(rho_bar) terms and is
     cutoff-dependent (asymptotic exponent 1 - b/(mu^2+b)) and NEGATIVE:
     not a physical inertia. Grand-canonical bookkeeping favored.
  2. NUMERIC (blind two-background solve): GC exponent = 1.0000 both
     directions; canonical ~0.44-0.49 at R=400*xi, drifting to 2/3.
  3. PIPELINE: for every bookkeeping a in {0, 2/3, 1} (m ∝ (1+d)^a/c_s^2):
       - NO underdensity reproduces the Hubble tension (net factor < 1
         for all d<0: SN-calibration bias overwhelms the expansion boost).
       - A vacuum OVERDENSITY does: d = +3.6% (a=1), +4.3% (2/3), +7.8% (0).
     Mechanism: c_s lower inside -> masses higher -> M_Ch lower -> calibrator
     SNe (z<0.01, inside) dimmer -> M_B mis-set -> H0 overestimated.
     Predictions: no H0(z) trend; sirens/TDCOSMO should return the global
     H0 = 68.15; SN-ladder only is offset.

Units: 2b = 1 (xi = 1), c = 1, rho_0 = 1. mu2 = mu^2 (ratio mu^2/b = 2 here).
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_bvp, simpson
from scipy.optimize import brentq

# ---------------- symbolic structure ----------------
def symbolic_structure():
    rb, r0, b, mu, u, rho = sp.symbols('rho_bar rho_0 b mu u rho', positive=True)
    w2 = mu**2 - b*sp.log(rb/r0)
    U  = sp.integrate(mu**2 - b*sp.log(rho/r0), (rho, 0, rho))
    f2 = rb*u**2
    core = sp.simplify(w2*(f2-rb) + U.subs(rho,f2) - U.subs(rho,rb))
    gc   = sp.simplify(core - 2*w2*(f2-rb))
    return sp.simplify(gc/rb)          # must be rho_bar-free

# ---------------- profile + energies ----------------
b = 0.5
def solve_profile(rb, R=400.0):
    r = np.geomspace(1e-3, R, 4000)
    def rhs(r, y):
        f, fp = y
        with np.errstate(all='ignore'):
            fpp = -fp/r + f/r**2 - b*f*np.log(np.maximum(f**2,1e-300)/rb)
        return np.vstack([fp, fpp])
    def bc(ya, yb):
        return np.array([ya[0], yb[0]-np.sqrt(rb)*(1+1/(2*b*R**2))])
    y0 = np.vstack([np.sqrt(rb)*np.tanh(r/2), np.sqrt(rb)/2/np.cosh(r/2)**2])
    return solve_bvp(rhs, bc, r, y0, tol=1e-8, max_nodes=200000)

def energies(rb, mu2=1.0, R=400.0):
    sol = solve_profile(rb, R)
    r = np.geomspace(1e-3, R, 20000)
    f, fp = sol.sol(r)
    w2 = mu2 - b*np.log(rb)
    grad = fp**2 + f**2/r**2
    U = lambda x: x*(b+mu2) - b*x*np.log(np.maximum(x,1e-300))
    core = w2*(f**2-rb) + U(f**2) - U(rb)
    E_can = simpson(2*np.pi*r*(grad+core), x=r)
    E_gc  = simpson(2*np.pi*r*(grad+core-2*w2*(f**2-rb)), x=r)
    return E_can, E_gc

# ---------------- H0 pipeline ----------------
cs2f = lambda d: 1/(1+2*np.log(1+d))
Gf   = lambda d: cs2f(d)/(1+d)
def net_H0_factor(d, a):
    cs2, G = cs2f(d), Gf(d); cs = np.sqrt(cs2)
    boost = np.sqrt(0.315*G + 0.685)
    m   = (1+d)**a/cs2
    MCh = (cs/G)**1.5/m**2
    bias = 1/np.sqrt(MCh*cs2)
    return boost*bias

if __name__ == '__main__':
    print("GC integrand / rho_bar =", symbolic_structure())
    E0c, E0g = energies(1.0)
    for rb in (1.15, 0.85):
        Ec, Eg = energies(rb)
        print(f"rb={rb}: canonical a={np.log(Ec/E0c)/np.log(rb):+.4f}  "
              f"GC a={np.log(Eg/E0g)/np.log(rb):+.4f}")
    for a in (1.0, 2/3, 0.0):
        try:
            dpos = brentq(lambda d: net_H0_factor(d,a)-1.0718, 1e-4, 0.35)
            print(f"a={a:.2f}: tension at delta={dpos*100:+.2f}% (overdensity)")
        except ValueError:
            print(f"a={a:.2f}: no overdensity solution")
        try:
            brentq(lambda d: net_H0_factor(d,a)-1.0718, -0.35, -1e-4)
        except ValueError:
            print(f"a={a:.2f}: no underdensity solution (mechanism sign-definite)")
