"""
p2_continuity_check.py

Verifies the two numerical claims introduced by the P2 v20 -> v21 patches.

CLAIM 1 (P2-PATCH-03): for the Painleve-Gullstrand profile v = sqrt(2GM/r),
the fractional density buildup per dynamical time is EXACTLY 3/2, independent
of M, r, and the equation of state.  The superseded text claimed
delta_rho/rho_0 ~ U ~ 1e-6 per free-fall time, which is wrong by ~7e5.

CLAIM 2 (P2-PATCH-04): the inward mass flux 4 pi r^2 rho_0 v(r) scales as
r^(3/2), so a radius-independent sink rate N*Gamma_sink can balance it at a
single radius only.

Also reports the screened-Poisson range L_* = xi/sqrt(2) referenced in
P2-PATCH-02.
"""

import sympy as sp
import math

# =====================================================================
# CLAIM 1 -- symbolic, exact
# =====================================================================
r, G, M, rho0 = sp.symbols('r G M rho_0', positive=True)

v = sp.sqrt(2*G*M/r)                                   # PG profile
div_v = sp.simplify(sp.diff(r**2 * v, r) / r**2)       # spherical divergence
t_dyn = r / v                                          # dynamical time

print("=" * 70)
print("CLAIM 1: fractional density buildup per dynamical time")
print("-" * 70)
print(f"  v_PG(r)                 = {v}")
print(f"  div v                   = {sp.simplify(div_v)}")
print(f"  check div v == (3/2)v/r : {sp.simplify(div_v - sp.Rational(3,2)*v/r) == 0}")
print(f"  t_dyn = r/v             = {sp.simplify(t_dyn)}")

buildup = sp.simplify(div_v * t_dyn)
print(f"\n  (div v) * t_dyn         = {buildup}")
print(f"  free of M, r?           = {buildup.free_symbols == set()}")
assert buildup == sp.Rational(3, 2), "buildup is not exactly 3/2"
print("  => EXACTLY 3/2, independent of M, r, and the EOS.")

# alternative dynamical-time convention
t_ff = sp.sqrt(r**3/(G*M))
print(f"\n  with t_ff = sqrt(r^3/GM): (div v)*t_ff = {sp.simplify(div_v*t_ff)}"
      f"  (= 3/sqrt(2) ~ {float(sp.simplify(div_v*t_ff)):.4f})")
print("  Either convention gives an O(1) number, never O(U).")

# =====================================================================
# CLAIM 1 -- numerical, at the solar limb
# =====================================================================
c = 2.99792458e8
G_n = 6.674e-11
Msun = 1.989e30
Rsun = 6.957e8

v_n = math.sqrt(2*G_n*Msun/Rsun)
div_n = 1.5*v_n/Rsun
U = G_n*Msun/(Rsun*c**2)
tdyn_n = Rsun/v_n

print("\n" + "=" * 70)
print("Numerical check at the solar limb")
print("-" * 70)
print(f"  v_PG          = {v_n:.4e} m/s   (v/c = {v_n/c:.3e})")
print(f"  div v         = {div_n:.4e} 1/s")
print(f"  t_dyn = r/v   = {tdyn_n:.1f} s = {tdyn_n/60:.1f} min")
print(f"  buildup/t_dyn = {div_n*tdyn_n:.6f}          <- 3/2")
print(f"  U = GM/Rc^2   = {U:.4e}          <- superseded claim")
print(f"  error factor  = {div_n*tdyn_n/U:.3e}")

# =====================================================================
# CLAIM 2 -- flux scaling
# =====================================================================
flux = sp.simplify(4*sp.pi*r**2*rho0*v)
print("\n" + "=" * 70)
print("CLAIM 2: inward mass flux scaling")
print("-" * 70)
print(f"  4 pi r^2 rho_0 v(r) = {flux}")
power = sp.simplify(sp.log(flux).diff(r)*r)
print(f"  d ln(flux)/d ln r   = {power}   -> flux ~ r^(3/2)")
print("  A radius-independent N*Gamma_sink can match this at ONE radius only.")

# =====================================================================
# screened-Poisson range quoted in P2-PATCH-02
# =====================================================================
xi = sp.symbols('xi', positive=True)
k = sp.symbols('k', positive=True)
# 1 + (xi^2/2) k^2 = 0  ->  k = i*sqrt(2)/xi  ->  range 1/|k| = xi/sqrt(2)
L_star = sp.simplify(1/sp.sqrt(sp.Rational(2,1))*xi)
print("\n" + "=" * 70)
print("Screened-Poisson range (P2-PATCH-02)")
print("-" * 70)
print(f"  delta_v - (xi^2/2) lap delta_v = -Phi/c_s^2")
print(f"  Green's function range L_* = xi/sqrt(2) = {L_star}")
print("  Bounded response: cannot produce a long-range 1/r potential.")
print("=" * 70)
