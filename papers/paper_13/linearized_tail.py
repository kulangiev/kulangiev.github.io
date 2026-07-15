"""
linearized_tail.py  the coefficient is
N'(f0) - mu = 2 rho0 V''(rho0) = -2b < 0, so the nonrelativistic
static amplitude equation is oscillatory and the uniform nonrel log
condensate is modulationally unstable. The screening that Sec. 4 of
the no-go paper uses comes from the RELATIVISTIC gapped amplitude
branch omega^2 = c^2 k^2 + 2 b c^2 of the companion light-bending
paper.)

This script verifies, symbolically and numerically:
  1. General GPE linearization coefficient C = 2 rho0 V''(rho0);
     standard GPE (V = g rho^2/2): C = +2 g rho0 > 0  -> Yukawa (check);
     log potential: C = -2b < 0 -> oscillatory, NOT screened.
  2. Nonrelativistic log EOS: P = -b rho, dP/drho = -b < 0
     (modulational instability of the uniform background).
  3. Relativistic rescue: cs^2/c^2 = rho V''/(rho V'' + 2 V')
     = 1/[2 ln(rho/rho_c) + 3] > 0 at background (both factors
     negative), and the static equation of the gapped branch,
     u'' + (2/r) u' = 2b u, decays as the Yukawa e^{-sqrt(2b) r}/r
     (numerical integration + decay-rate fit).
Outputs: printed verdicts + figure linearized_tail.png.
Units: hbar_eff = c = 1, b = 1, rho_c = e rho0.
"""
import numpy as np
import sympy as sp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------- 1. symbolic: linearization coefficient ----------
rho, rho0, rhoc, b, g = sp.symbols('rho rho_0 rho_c b g', positive=True)
print("=" * 66)
print("1. GPE linearization about uniform background: C = 2 rho0 V''(rho0)")
print("=" * 66)
V_std = sp.Rational(1, 2) * g * rho**2
C_std = sp.simplify(2 * rho0 * sp.diff(V_std, rho, 2).subs(rho, rho0))
print(f"   standard GPE V = g rho^2/2 :  C = {C_std}  > 0  -> Yukawa (textbook healing)")
V_log = -b * rho * sp.log(rho / rhoc)
C_log = sp.simplify(2 * rho0 * sp.diff(V_log, rho, 2).subs(rho, rho0))
print(f"   log potential              :  C = {C_log}  < 0  -> OSCILLATORY (no nonrel screening)")

P_log = sp.simplify(rho * sp.diff(V_log, rho) - V_log)
print(f"   nonrel pressure P = rho V' - V = {P_log},  dP/drho = {sp.diff(P_log, rho)} < 0")
print("   => uniform nonrelativistic log condensate is MODULATIONALLY UNSTABLE.")
print("      (Runaway growth in nonrel relaxation runs is this physics, not numerics.)")

# ---------- 2. symbolic: relativistic sound speed ----------
print("\n" + "=" * 66)
print("2. Relativistic (k-essence) sound speed: cs^2/c^2 = rV''/(rV'' + 2V')")
print("=" * 66)
num = sp.simplify(rho * sp.diff(V_log, rho, 2))
den = sp.simplify(rho * sp.diff(V_log, rho, 2) + 2 * sp.diff(V_log, rho))
cs2 = sp.simplify(num / den)
print(f"   numerator   = {num}   (negative)")
print(f"   denominator = {den}   (negative)")
print(f"   cs^2/c^2    = {sp.simplify(cs2)}")
cs2_bg = sp.simplify(cs2.subs(rho, rhoc / sp.E))
print(f"   at background rho0 = rho_c/e :  cs^2/c^2 = {cs2_bg}  -> stable, cs = c.")

# ---------- 3. numerical: relativistic Yukawa vs nonrel oscillation ----------
print("\n" + "=" * 66)
print("3. Static amplitude equation u'' + (2/r)u' = K u  (b = 1)")
print("=" * 66)
bval = 1.0
r0, rmax, n = 0.5, 20.0, 40000
r = np.linspace(r0, rmax, n); dr = r[1] - r[0]

def backward_yukawa(K):
    """w = u*r turns u'' + (2/r)u' = K u into w'' = K w exactly (3D).
    Integrate BACKWARD from r_max: the decaying solution is stable there."""
    kap = np.sqrt(K)
    w = np.zeros(n)
    w[-1] = 1.0
    w[-2] = np.exp(+kap * dr)          # w ~ e^{-kap r}: w(r-dr) = w(r) e^{+kap dr}
    for i in range(n - 2, 0, -1):
        w[i - 1] = 2 * w[i] - w[i + 1] + dr**2 * K * w[i]
    return w / r

def forward_oscillatory(K):
    """K < 0: forward integration of w'' = K w is stable (oscillatory)."""
    w = np.zeros(n); w[0], w[1] = 1.0, 1.0
    for i in range(1, n - 1):
        w[i + 1] = 2 * w[i] - w[i - 1] + dr**2 * K * w[i]
    return w / r

u_rel = backward_yukawa(+2 * bval)
u_nr  = forward_oscillatory(-2 * bval)

# decay-rate fit on the relativistic solution: u ~ e^{-kappa r}/r
m = (r > 2) & (r < 12) & (u_rel > 0)
kappa = -np.polyfit(r[m], np.log(np.abs(u_rel[m]) * r[m]), 1)[0]
print(f"   relativistic K = +2b : fitted decay rate kappa = {kappa:.4f}"
      f"   (exact sqrt(2b) = {np.sqrt(2*bval):.4f})")
print(f"   nonrelativistic K = -2b : sign changes in u(r) = "
      f"{int(np.sum(np.sign(u_nr[1:]) != np.sign(u_nr[:-1])))}  -> oscillatory, no screening")
ok = abs(kappa - np.sqrt(2 * bval)) < 0.02
print(f"\nVERDICT: relativistic Yukawa screening at xi_g = 1/sqrt(2b) "
      f"{'CONFIRMED' if ok else 'NOT confirmed -- investigate'} ;"
      " nonrelativistic route oscillatory/unstable, as the corrected Sec. 4 states.")

# ---------- figure ----------
# normalize numerical solution so u*r = 1 at r = 2 for a clean overlay
i2 = np.argmin(np.abs(r - 2.0))
w_num = np.abs(u_rel) * r / (np.abs(u_rel[i2]) * r[i2])
w_exact = np.exp(-np.sqrt(2 * bval) * (r - 2.0))
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].semilogy(r, w_num, lw=2, label="numerical (backward integration)")
ax[0].semilogy(r, w_exact, "r--", lw=1.5, label=r"exact $e^{-\sqrt{2b}\,r}$")
ax[0].set_xlabel("r"); ax[0].set_ylabel(r"$|u|\,r$ (normalized)")
ax[0].set_title(r"Relativistic amplitude branch $\omega^2=c^2k^2+2bc^2$: screened")
ax[0].legend(); ax[0].set_xlim(0.5, 20)
ax[1].plot(r, u_nr, lw=2,
           label=r"nonrelativistic linearization ($C=2\rho_0 V''=-2b$)")
ax[1].axhline(0, color="k", lw=0.5)
ax[1].set_xlabel("r"); ax[1].set_ylabel(r"$u(r)$")
ax[1].set_title("Nonrelativistic reduction: oscillatory (unstable)")
ax[1].legend(); ax[1].set_xlim(0.5, 20)
plt.tight_layout(); plt.savefig("linearized_tail.png", dpi=200, facecolor="white")
print("saved linearized_tail.png (publication overlay)")
