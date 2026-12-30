"""
induced_G.py

Sakharov-induced Newton constant from the a_2 heat-kernel coefficient.

  a_2(1,D) = (4 pi)^{-n/2} (1/6) Int tr{6E + R}        [ch4, eq. a2nobou]
  S        = tr{6E + R} / R                            (pure number per field)

Endomorphisms E taken from ch3:
  scalar (non-minimal xi_c):  E = -xi_c R          , bundle dim 1
  Dirac spinor             :  E = -R/4             , bundle dim 4   [ch3 l.329]
  gauge vector             :  E^mu_nu = -R^mu_nu   , bundle dim n   [ch3 eq. EYM]
  ghost (scalar Laplacian) :  E = 0                , bundle dim 1
  vector total = vector - 2 * ghost                                 [ch4 l.537]

Statistics: bosonic loops enter W = -(1/2) Int dt/t Tr e^{-tD};
a Dirac field enters with the opposite sign, so its contribution is -S_bundle.

Proper-time cutoff t >= xi^2 gives
  W  ⊃  -(1/2) a_2 / xi^2  =  -(S / (192 pi^2 xi^2)) Int sqrt(g) R
matching  (1/(16 pi G)) Int sqrt(g) R  gives   G = 12 pi xi^2 / S,
i.e.  kappa = 12 pi / S   in  G = kappa xi^2 c^3 / hbar.

WARNING: the a_2 -> 1/G step is regularization dependent (quadratic
divergence).  S is scheme independent; kappa is not.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

OUTDIR = os.path.dirname(os.path.abspath(__file__))
N_DIM = 4
L_PLANCK = 1.616255e-35  # m


# ----------------------------------------------------------------------
# S per field type,  S = tr{6E + R}/R
# ----------------------------------------------------------------------
def S_scalar(xi_c=0.0):
    """E = -xi_c R, bundle dim 1"""
    return 6 * (-xi_c) + 1


def S_dirac():
    """E = -R/4 on a 4-dim bundle; fermion loop flips the overall sign"""
    bundle = 4 * (6 * (-0.25) + 1)          # = -2
    return -bundle                          # = +2


def S_weyl():
    return 0.5 * S_dirac()


def S_gauge_vector():
    """tr E = -R (from E^mu_nu = -R^mu_nu), bundle dim n; minus 2 scalar ghosts"""
    vec = 6 * (-1.0) + N_DIM                # = -2
    ghost = S_scalar(0.0)                   # = +1
    return vec - 2 * ghost                  # = -4


def kappa_of_S(S):
    return 12 * np.pi / S if S != 0 else np.inf


# ----------------------------------------------------------------------
def main():
    print("=" * 62)
    print("S = tr{6E+R}/R   per field   (verified against ch3 / ch4)")
    print("=" * 62)
    rows = [
        ("real scalar, minimal      ", S_scalar(0.0)),
        ("real scalar, conformal 1/6", S_scalar(1 / 6)),
        ("Dirac fermion             ", S_dirac()),
        ("Weyl fermion              ", S_weyl()),
        ("gauge vector + 2 ghosts   ", S_gauge_vector()),
    ]
    for name, s in rows:
        print(f"  {name} : S = {s:+.3f}")

    # ------------------------------------------------------------------
    # Standard Model content
    # ------------------------------------------------------------------
    print()
    print("=" * 62)
    print("Standard Model, all fields treated as light w.r.t. the cutoff")
    print("=" * 62)

    n_gauge = 8 + 3 + 1          # SU(3) x SU(2) x U(1)
    n_higgs_real = 4             # complex doublet
    weyl_per_gen = 15            # Q(6) u(3) d(3) L(2) e(1)

    for label, n_gen, nu_R, xi_c in [
        ("SM, minimal Higgs, no nu_R ", 3, 0, 0.0),
        ("SM, minimal Higgs, 3 nu_R  ", 3, 3, 0.0),
        ("SM, conformal Higgs, no nu_R", 3, 0, 1 / 6),
        ("SM, conformal Higgs, 3 nu_R ", 3, 3, 1 / 6),
    ]:
        n_weyl = n_gen * weyl_per_gen + nu_R
        S_s = n_higgs_real * S_scalar(xi_c)
        S_v = n_gauge * S_gauge_vector()
        S_f = n_weyl * S_weyl()
        S = S_s + S_v + S_f
        k = kappa_of_S(S)
        xi = L_PLANCK / np.sqrt(abs(k)) if np.isfinite(k) and k != 0 else np.nan
        sign = "G > 0" if S > 0 else ("G < 0  !!" if S < 0 else "G undefined")
        print(f"  {label}: scal {S_s:+6.1f}  vec {S_v:+6.1f}  ferm {S_f:+6.1f}"
              f"  ->  S = {S:+6.1f}   kappa = {k:+8.2f}   {sign}")
        if np.isfinite(xi):
            print(f"{'':32}xi = l_P/sqrt(kappa) = {xi:.3e} m")

    # ------------------------------------------------------------------
    # sensitivity of the SM residue to the neutrino / Higgs sector
    # ------------------------------------------------------------------
    print()
    print("=" * 62)
    print("sensitivity: S vs number of right-handed neutrinos and Higgs xi_c")
    print("=" * 62)
    nuR = np.arange(0, 7)
    fig, ax = plt.subplots(figsize=(7, 4.2))
    for xi_c, style in [(0.0, "-o"), (1 / 12, "-s"), (1 / 6, "-^")]:
        S = (n_higgs_real * S_scalar(xi_c)
             + n_gauge * S_gauge_vector()
             + (3 * weyl_per_gen + nuR) * S_weyl())
        ax.plot(nuR, S, style, label=rf"$\xi_c$ = {xi_c:.4f}")
        print(f"  xi_c = {xi_c:.4f} : S = {np.round(S,2)}")
    ax.axhline(0, color="k", lw=1.0)
    ax.fill_between([-0.3, 6.3], -60, 0, color="red", alpha=0.07)
    ax.text(0.1, -8, "G < 0", color="red", fontsize=10)
    ax.set_xlim(-0.3, 6.3)
    ax.set_xlabel("number of right-handed neutrinos")
    ax.set_ylabel(r"$S=\mathrm{tr}\{6E+R\}/R$  (total)")
    ax.set_title("induced Newton constant: sign of the Standard Model residue")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    out = os.path.join(OUTDIR, "induced_G_sign.png")
    fig.savefig(out, dpi=150)
    print(f"\nplot saved: {out}")

    print()
    print("kappa = 12 pi / S   ->   kappa = {:.3f} for S = 1".format(kappa_of_S(1)))
    print("NOTE: S is scheme independent; the a_2 -> 1/G step is not.")


if __name__ == "__main__":
    main()
