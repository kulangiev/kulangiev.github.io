"""
static_channel_nogo_verification.py

Verifies the theorems underlying the conversion of P4 into a no-go paper.
All results follow from the DERIVED static acoustic metric (see
relativistic_acoustic_prefactor.py):

    g_00 = -rho c_s ,   g_ij = (rho/c_s) delta_ij      [Omega^2 = rho/c_s, D=4]

Local EOS exponent:  alpha = dln c_s / dln rho,  c_s = c(1 + alpha*delta).

T1  timelike sector : Phi^(1) = (1+alpha)/2 * delta
T2  null sector     : n - 1 = -alpha*delta     (prefactor-independent)
T3  PPN             : gamma_static = (alpha-1)/(alpha+1)  -- NO alpha gives 1
T4  log EOS         : alpha = -1 => Phi^(1)=0, Phi = +delta^2/2 (repulsive)
"""

import sympy as sp

d, al = sp.symbols('delta alpha', real=True)

def lin(e):
    return sp.simplify(sp.series(e, d, 0, 2).removeO().coeff(d, 1))

# ---------------------------------------------------------------------------
# Normalized static acoustic metric, general barotropic EOS
# ---------------------------------------------------------------------------
g00 = -(1 + d) * (1 + al*d)          # -rho c_s  / (rho_0 c)
gij =  (1 + d) / (1 + al*d)          #  rho/c_s  / (rho_0/c)

print("=" * 72)
print("T1/T2:  weak-field split, general alpha")
print("-" * 72)

# Weak field:  g00 = -(1 + 2 Phi) ;  gij = (1 - 2 Psi)
Phi = sp.simplify((-g00 - 1)/2)
Psi = sp.simplify(( 1 - gij)/2)
print(f"  Phi^(1) = {lin(Phi)} * delta        [timelike / rotation curves]")
print(f"  Psi^(1) = {lin(Psi)} * delta")

# null sector: n = c/c_s
n_minus_1 = sp.simplify(1/(1 + al*d) - 1)
print(f"  n - 1   = {lin(n_minus_1)} * delta   [null / lensing]")
print()

# ---------------------------------------------------------------------------
# T3: PPN gamma.  Will Box 2:  g00 = -1 + 2U ,  gij = (1 + 2 gamma U)
# ---------------------------------------------------------------------------
print("=" * 72)
print("T3:  PPN gamma for the static acoustic metric")
print("-" * 72)
U      = sp.simplify((g00 + 1)/2)          # g00 = -1 + 2U
gammaU = sp.simplify((gij - 1)/2)          # gij =  1 + 2 gamma U
gamma  = sp.simplify(lin(gammaU) / lin(U))
print(f"  gamma_static = {sp.simplify(gamma)}")
print(f"  factored     = {sp.factor(sp.simplify(gamma))}")

print(f"\n  cross-checks:")
print(f"    alpha = 0   -> gamma = {sp.simplify(gamma.subs(al, 0))} "
      f"  (constant c_s => conformally flat => Nordstrom, known gamma = -1)")
print(f"    pole at alpha = {sp.solve(sp.denom(sp.together(gamma)), al)}")
sol = sp.solve(sp.Eq(sp.simplify(gamma), 1), al)
print(f"    solutions of gamma_static = 1 :  {sol}   <-- EMPTY: no EOS works")
print(f"    limit alpha -> oo : {sp.limit(gamma, al, sp.oo)}  (approached, never attained)")

# independent route: GR demands n-1 = 2U
print(f"\n  independent route (GR requires n - 1 = 2U):")
lhs, rhs = lin(n_minus_1), 2*lin(U)
print(f"    n-1 coeff = {lhs} ,  2U coeff = {rhs}")
print(f"    equality requires: {sp.simplify(sp.Eq(lhs, rhs))}   <-- contradiction")
print()

# ---------------------------------------------------------------------------
# T4: the logarithmic EOS specifically
# ---------------------------------------------------------------------------
print("=" * 72)
print("T4:  logarithmic EOS,  c_s^2/c^2 = 1/[2 ln(rho/rho_c) + 3],  rho_c = e rho_0")
print("-" * 72)
Csq = 1/(2*sp.log(1 + d) + 1)
C   = sp.sqrt(Csq)
alpha_log = sp.simplify(sp.diff(sp.log(C), d) * (1 + d))
print(f"  alpha(delta) = {alpha_log}")
print(f"  alpha(0)     = {sp.simplify(alpha_log.subs(d, 0))}")
print(f"  identity alpha = -(c_s/c)^2 : {sp.simplify(alpha_log + Csq) == 0}")

Phi_log = sp.simplify((-(-(1 + d)*C) - 1)/2)
ser = sp.expand(sp.series(Phi_log, d, 0, 4).removeO())
print(f"\n  Phi(delta) = {ser}")
print(f"     O(delta)   : {ser.coeff(d,1)}   <-- vanishes")
print(f"     O(delta^2) : {ser.coeff(d,2)}   <-- positive => REPULSIVE")

print(f"\n  gamma at the log-EOS background: alpha = -1 is the POLE of gamma_static")
print(f"  n - 1 at alpha = -1: {sp.simplify(lin(n_minus_1).subs(al,-1))} * delta"
      f"   (delta<0 => n<1 => diverging)")
print()

# ---------------------------------------------------------------------------
# numbers for P4's regime
# ---------------------------------------------------------------------------
print("=" * 72)
print("Numerical consequence at P4's amplitude |delta_v| ~ 1e-6")
print("-" * 72)
f = sp.lambdify(d, Phi_log, 'math')
for x in (-1e-6, -1e-4):
    print(f"  delta = {x:+.0e} :  Phi_true = {f(x):+.3e}   Phi_P4(=delta) = {x:+.3e}"
          f"   ratio = {abs(f(x)/x):.2e}")
print()
print("=" * 72)
print("SUMMARY")
print("  * Static density channel gives gamma_static = (alpha-1)/(alpha+1),")
print("    which equals 1 for NO value of alpha: the static channel can never")
print("    reproduce GR light bending, for ANY barotropic equation of state.")
print("  * The logarithmic EOS sits at alpha = -1, the pole, where in addition")
print("    the first-order potential vanishes identically.")
print("  * Leading potential is +delta^2/2: suppressed AND repulsive.")
print("  => the static density channel is closed. Gravity must live in the flow.")
print("=" * 72)
