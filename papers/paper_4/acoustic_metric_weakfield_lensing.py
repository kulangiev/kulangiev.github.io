"""
acoustic_metric_weakfield_lensing.py

Question: for a STATIC frozen well (v=0, delta_v = fractional vacuum-density
contrast) in the logarithmic superfluid vacuum, does the first-order density
perturbation survive in the metric, and what does it do to (a) null geodesics
(lensing) and (b) timelike geodesics (rotation curves)?

EOS (P1/P9, exact):   c_s^2/c^2 = 1 / [ 1 + 2 ln(1 + delta_v) ]
                      (this is 2 ln(rho/rho_c)+3 with rho=rho0(1+dv), rho_c=e rho0)

Static acoustic line element (v=0):  ds^2 = Omega^2 [ -c_s^2 dt^2 + dx^2 ],
with conformal prefactor Omega^2 ~ rho^a c_s^b.  The exponents (a,b) are the
CRUX: the non-relativistic Unruh factor is rho/c_s (a=1,b=-1), but the
relativistic acoustic metric prefactor differs and is NOT fixed a priori.
We keep (a,b) symbolic and let the split decide what depends on the convention
and what does not.

Convention: c = 1.  rho = rho0(1+delta_v).  Weak field to first order in delta_v.
Standard weak-field form:  g_00 = -(1 + 2 Phi),  g_ii = (1 - 2 Psi).
Massive tracers (rotation curves) feel  Phi.
Light deflection index:  n - 1 = -(Phi + Psi)   (equivalently n = c / local light speed).
"""

import sympy as sp

dv, a, b = sp.symbols('delta_v a b', real=True)

# --- EOS, exact ---
Csq = 1 / (1 + 2*sp.log(1 + dv))      # (c_s/c)^2
C   = sp.sqrt(Csq)                     # c_s/c  (local light speed, c=1 units)

# --- conformal prefactor Omega^2 ~ rho^a c_s^b, normalized to background=1 ---
W = (1 + dv)**a * C**b                 # Omega^2 / Omega_0^2

# --- normalized static metric components ---
g00 = -W * Csq                         # g_00  (= -Omega^2 c_s^2, normalized)
gii =  W                               # g_ii  (isotropic)

def lin(expr):
    """first-order coefficient of delta_v (the weak-field piece)"""
    return sp.simplify(sp.series(expr, dv, 0, 2).removeO().coeff(dv, 1))

def quad(expr):
    """second-order coefficient of delta_v"""
    return sp.simplify(sp.series(expr, dv, 0, 3).removeO().coeff(dv, 2))

# ---------------------------------------------------------------------------
# NULL SECTOR (lensing): coordinate light speed^2 = |g00|/gii ; n = 1/speed
# ---------------------------------------------------------------------------
light_speed_sq = sp.simplify((-g00) / gii)          # should reduce to Csq
n_index        = 1 / sp.sqrt(light_speed_sq)        # refractive index n = c/c_s
n_minus_1_lin  = lin(n_index - 1)
n_minus_1_quad = quad(n_index - 1)

# ---------------------------------------------------------------------------
# WEAK-FIELD POTENTIALS
#   g00 = -(1 + 2 Phi)  ->  Phi = (-g00 - 1)/2
#   gii =  (1 - 2 Psi)  ->  Psi = (1 - gii)/2
# ---------------------------------------------------------------------------
Phi = (-g00 - 1) / 2
Psi = ( 1 - gii) / 2
Phi_lin = lin(Phi)              # timelike potential -> rotation curves
Psi_lin = lin(Psi)
defl    = -(Phi + Psi)          # light-deflection potential
defl_lin = lin(defl)

print("="*70)
print("NULL SECTOR (lensing) -- should be independent of (a,b):")
print(f"   local light speed^2 = |g00|/gii = {light_speed_sq}")
print(f"   n - 1  (O(dv))       = {n_minus_1_lin}")
print(f"   n - 1  (O(dv^2))     = {n_minus_1_quad}")
print(f"   -(Phi+Psi) (O(dv))   = {defl_lin}   [cross-check, must match n-1]")
print()
print("TIMELIKE SECTOR (rotation curves) -- depends on conformal (a,b):")
print(f"   Phi  (O(dv))         = {Phi_lin}")
print(f"   Psi  (O(dv))         = {Psi_lin}")
print()

# ---------------------------------------------------------------------------
# Evaluate specific conventions
# ---------------------------------------------------------------------------
conventions = {
    "non-rel Unruh  Omega^2=rho/c_s   (a=1,b=-1)": {a: 1, b: -1},
    "P4-implicit    Omega^2=const     (a=0,b=0)" : {a: 0, b: 0},
    "rel^2          Omega^2=(rho/c_s)^2 (a=2,b=-2)": {a: 2, b: -2},
}
print("="*70)
print("Phi (rotation-curve potential) and n-1 (lensing) per convention:")
print(f"   [P4 requires  Phi = +delta_v  (attractive well, delta_v<0 -> Phi<0)]")
print("-"*70)
for name, sub in conventions.items():
    Phi_c = sp.simplify(Phi_lin.subs(sub))          # coefficient of delta_v
    n_c   = sp.simplify(n_minus_1_lin.subs(sub))    # coefficient of delta_v
    tag = "   <-- matches P4 (attractive)" if Phi_c == 1 else ""
    print(f"  {name}")
    print(f"       Phi = ({Phi_c})*delta_v   |  n-1 = ({n_c})*delta_v{tag}")
print("-"*70)

# which (a,b) reproduce P4's attractive rotation curve Phi = +delta_v ?
# Phi_lin is the coefficient of delta_v; set it equal to 1.
ab_condition = sp.solve(sp.Eq(Phi_lin, 1), a - b)   # solve for the combination
amb = sp.solve(sp.Eq(Phi_lin, 1), a)[0]
print(f"\nP4's Phi=+delta_v requires:  a - b = {sp.simplify(amb - b)}"
      f"   (Phi_coeff = (a-b-2)/2 = 1)")
print()
print("="*70)
print("VERDICT")
print("  * n-1 = delta_v EXACTLY, for every (a,b): the conformal factor")
print("    cancels from the null sector. Underdense well (delta_v<0) => n<1")
print("    => light bends AWAY. Anti-lensing is convention-INDEPENDENT.")
print("  * Phi (rotation curves) = (a-b-2)/2 * delta_v: entirely set by the")
print("    conformal exponents. Non-rel Unruh gives Phi=0 (curves die);")
print("    P4's own 'read off c_s^2' gives the WRONG SIGN; only a specific")
print("    relativistic factor (a-b=4) yields P4's attractive Phi=+delta_v.")
print("  => Lensing cannot be fixed by any conformal choice; rotation curves")
print("     hinge on an exponent P4 never derives (and misreads).")
print("="*70)
