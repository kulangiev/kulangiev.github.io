"""
ncg_zeta.py

Determine the non-minimal curvature coupling zeta of a scalar arising as an
inner fluctuation of the Dirac operator in an almost-commutative geometry,
i.e. the coefficient produced by the Chamseddine-Connes spectral action.

Conventions are Vassilevich's, taken from ch3/ch4:

  Laplace type operator     D = -(nabla^2 + E)                    [ch3 laplaceb]
  scalar action             L = Int sqrt(g) [ (nabla Phi)^2 + xi R Phi^2 ]
  scalar endomorphism       E = -(1/2)U'' - xi R                  [ch3 omEscal]
  conformal value           xi = (n-2)/(4(n-1)) = 1/6 at n=4      [ch3 confxi]
  spinor endomorphism       E = -R/4 + (1/4)[gamma^mu,gamma^nu]F  [ch3 l.329]
  a_2 = (4pi)^{-n/2}(1/6) Int tr{6E + R}                          [ch4 a2nobou]
  a_4 = (4pi)^{-n/2}(1/360) Int tr{60 E_;kk + 60 R E + 180 E^2
                                  + 12 R_;kk + 5R^2 - 2 Ric^2
                                  + 2 Riem^2 + 30 Omega^2}        [ch4 a4nobou]

Construction.  Take  Dslash = gamma^mu nabla_mu + gamma_5 (x) Phi  with Phi
hermitian on a finite internal space.  Then

  {gamma^mu nabla_mu , gamma_5 Phi} = - gamma_5 gamma^mu (nabla_mu Phi)

(the first-order pieces cancel), so

  Dslash^2 = Dslash_M^2 + Phi^2 - gamma_5 gamma^mu (nabla_mu Phi)
           = -(nabla^2 + E),
  E = -R/4 - Phi^2 + gamma_5 gamma^mu (nabla_mu Phi).

The R|h|^2 term comes from a_4, not a_2: from 60 R E and from the cross term
in 180 E^2.  The kinetic term comes from the X^2 piece of 180 E^2.  Their
ratio is zeta.  Everything below is computed with explicit matrices so that
no sign is tracked by hand.

Minimal internal space: N_F = 2, Phi = [[0, h], [h*, 0]] -- the smallest
finite Dirac operator whose inner fluctuation is a complex scalar.
"""

import sympy as sp
import itertools

# ----------------------------------------------------------------------
# Euclidean gamma matrices, {g^mu, g^nu} = 2 delta^{mu nu}, hermitian
# ----------------------------------------------------------------------
I2 = sp.eye(2)
s1 = sp.Matrix([[0, 1], [1, 0]])
s2 = sp.Matrix([[0, -sp.I], [sp.I, 0]])
s3 = sp.Matrix([[1, 0], [0, -1]])
Z2 = sp.zeros(2, 2)


def blk(a, b, c, d):
    return sp.Matrix(sp.BlockMatrix([[a, b], [c, d]]))


gam = [
    blk(Z2, s1, s1, Z2),
    blk(Z2, s2, s2, Z2),
    blk(Z2, s3, s3, Z2),
    blk(Z2, I2, -I2, Z2) * sp.I,      # gamma^4
]
g5 = gam[0] * gam[1] * gam[2] * gam[3]
g5 = sp.simplify(g5 * (1 / sp.sqrt(sp.simplify((g5 * g5)[0, 0]))))


def check_algebra():
    ok = True
    for m in range(4):
        for n in range(4):
            anti = sp.simplify(gam[m] * gam[n] + gam[n] * gam[m])
            want = 2 * sp.eye(4) if m == n else sp.zeros(4, 4)
            ok &= sp.simplify(anti - want) == sp.zeros(4, 4)
    ok &= sp.simplify(g5 * g5 - sp.eye(4)) == sp.zeros(4, 4)
    for m in range(4):
        ok &= sp.simplify(g5 * gam[m] + gam[m] * g5) == sp.zeros(4, 4)
    return ok


# ----------------------------------------------------------------------
# internal space and the fluctuation
# ----------------------------------------------------------------------
R = sp.symbols('R', real=True)
h, hc = sp.symbols('h hbar')                       # h and its conjugate
dh = sp.symbols('dh0 dh1 dh2 dh3')                 # partial_mu h
dhc = sp.symbols('dhb0 dhb1 dhb2 dhb3')            # partial_mu hbar

Phi = sp.Matrix([[0, h], [hc, 0]])
dPhi = [sp.Matrix([[0, dh[m]], [dhc[m], 0]]) for m in range(4)]

NF = Phi.shape[0]
DS = 4                                              # spinor dimension


def kron(A, B):
    return sp.Matrix(sp.kronecker_product(A, B))


def build_E():
    """E = -R/4 (x) 1  -  1 (x) Phi^2  +  gamma_5 gamma^mu (x) d_mu Phi"""
    E = -sp.Rational(1, 4) * R * kron(sp.eye(DS), sp.eye(NF))
    E += -kron(sp.eye(DS), Phi * Phi)
    for m in range(4):
        E += sp.I * kron(g5 * gam[m], dPhi[m])   # Dslash_M = i*gamma^mu nabla_mu
    return E


# ----------------------------------------------------------------------
def main():
    print("gamma algebra consistent:", check_algebra())

    E = build_E()

    # ---- calibration: Phi = 0 must reproduce E = -R/4 and S = -2 per Dirac
    E0 = E.subs({h: 0, hc: 0, **{d: 0 for d in dh}, **{d: 0 for d in dhc}})
    S_dirac = sp.simplify(sp.trace(6 * E0 + R * sp.eye(DS * NF)) / R) / NF
    print(f"calibration  tr{{6E+R}}/R per Dirac = {S_dirac}   (ch3/ch4 expect -2)")

    trE = sp.expand(sp.trace(E))
    trE2 = sp.expand(sp.trace(E * E))

    # ---- assemble the a_4 combination (total derivative 60 E_;kk dropped)
    a4 = sp.expand(60 * R * trE + 180 * trE2)

    modh = h * hc                                   # |h|^2
    kin = sum(dh[m] * dhc[m] for m in range(4))     # |partial h|^2

    c_R = sp.simplify(a4.coeff(R, 1).coeff(h, 1).coeff(hc, 1))
    c_kin = sp.simplify(sp.expand(a4).coeff(dh[0], 1).coeff(dhc[0], 1))

    print()
    print(f"coefficient of  R |h|^2      in [60 R trE + 180 trE^2] : {c_R}")
    print(f"coefficient of  |partial h|^2 in [60 R trE + 180 trE^2] : {c_kin}")

    zeta = sp.simplify(c_R / c_kin)
    print()
    print("Vassilevich convention  L = (nabla Phi)^2 + xi R Phi^2 :")
    print(f"    zeta = (R coeff)/(kinetic coeff) = {zeta}")
    print(f"    conformal value at n=4 would be  1/6 = {sp.Rational(1,6)}")

    S_scalar = sp.simplify(1 - 6 * zeta)
    print()
    print(f"    S per real scalar = 1 - 6 zeta = {S_scalar}")

    # ---- Standard Model total with this zeta
    n_gauge, n_weyl_gen, n_higgs_real = 12, 15, 4
    for label, nuR in [("no nu_R", 0), ("three nu_R", 3)]:
        S_tot = (n_higgs_real * S_scalar
                 + n_gauge * (-4)
                 + (3 * n_weyl_gen + nuR) * sp.Rational(1, 1))
        verdict = "G > 0" if S_tot > 0 else ("G < 0" if S_tot < 0 else "G undefined")
        print(f"    SM total, {label:11s}: S = {int(S_tot):>4}   {verdict}")

    print()
    print("cross-check against the published value:")
    print("  Chamseddine-Connes-Marcolli (hep-th/0610241) Thm 3.13 / eq (4.12)")
    print("  give xi_0 = 1/12 with the Higgs sector written as")
    print("      (1/2)|D_mu H|^2 - xi_0 R |H|^2 ,     with  s = -R  (their eq 3.35),")
    print("  i.e. R there is MINUS the scalar curvature.  Restoring s gives")
    print("      (1/2)[ |DH|^2 + (1/6) s |H|^2 ]  ->  zeta = +1/6  in the")
    print("  convention used here.  Conformal, as the literature states.")
    print()
    print("  NOTE: the factor i in Dslash_M = i gamma^mu nabla_mu is essential.")
    print("  Dropping it flips the sign of tr(X^2) and hence of zeta.")


if __name__ == "__main__":
    main()
