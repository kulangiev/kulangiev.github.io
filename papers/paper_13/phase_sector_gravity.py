"""
phase_sector_gravity.py
Verifies Sec. 5 of the no-go paper (Helmholtz crossed with the gap):
  (a) steady number-conserving radial phase flow at uniform density
      obeys r^2 v = const  ->  v ~ r^-2 (monopole wall);
  (b) imposing the PG profile v = A r^{-1/2} in the stationary
      Hamilton-Jacobi equation forces a 1/r enthalpy, i.e. a 1/r
      density tail (symbolic derivation printed);
  (c) the gapped amplitude sector admits NO 1/r static tail:
      substituting u = C/r into u'' + (2/r)u' - 2b u = 0 leaves the
      residual -2bC/r != 0; the actual solutions decay as
      e^{-sqrt(2b) r}/r (cross-checked in linearized_tail.py).
Conclusion printed: the gapless channel is divergence-free (EM);
the divergent channel is gapped -- gravity has no long-range carrier.
Symbolic (sympy) + trivial numerics. Instant on CPU.
"""
import sympy as sp

r, A, hbar, m, mu, b, C, cs, rho0 = sp.symbols(
    'r A hbar m mu b C c_s rho_0', positive=True)

print("=" * 64)
print("(a) continuity at uniform density: r^2 v = const")
print("=" * 64)
v = sp.Function('v')(r)
sol = sp.dsolve(sp.Eq(sp.diff(r**2 * v, r), 0), v)
print("   ", sol, "  ->  v ~ r^-2. Monopole wall, independent of EOS.")

print("\n" + "=" * 64)
print("(b) PG flow in the stationary Hamilton-Jacobi equation")
print("=" * 64)
sigma_p = m * A * r**sp.Rational(-1, 2) / hbar        # v = (hbar/m) sigma' = A r^{-1/2}
h_req = sp.simplify((mu - hbar**2 * sigma_p**2 / (2 * m)) / m)
print("    (hbar^2/2m) sigma'^2 + m h = mu   with   v = A r^{-1/2}")
print("    =>  h(r) =", h_req, "  -- a 1/r enthalpy well.")
drho = sp.simplify((h_req - mu / m) * rho0 / cs**2)
print("    =>  delta rho = rho0 (h - h0)/c_s^2 =", drho, "  ~  1/r density tail REQUIRED.")

print("\n" + "=" * 64)
print("(c) the gapped sector forbids the 1/r tail")
print("=" * 64)
u = C / r
residual = sp.simplify(sp.diff(u, r, 2) + (2 / r) * sp.diff(u, r) - 2 * b * u)
print("    substitute u = C/r into  u'' + (2/r)u' - 2b u = 0 :")
print("    residual =", residual, "  != 0  ->  1/r is NOT a solution.")
print("    General decaying solution: u = C e^{-sqrt(2b) r}/r  (Yukawa, range 1/sqrt(2b) ~ l_P).")

print("\nCONCLUSION: the phase (gapless) sector carries only divergence-free")
print("circulation -- electromagnetism; the divergent flow gravity requires")
print("needs a 1/r density tail the gapped amplitude sector cannot supply.")
print("A flow that is simultaneously divergent and gapless does not exist")
print("in the single-component condensate.")
