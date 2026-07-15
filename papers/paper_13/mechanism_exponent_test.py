"""
mechanism_exponent_test.py
Verifies rows 1-3 of the mechanism table (no-go paper, Sec. 3): the
steady far-field exponent produced by localized mechanical sources.
All exponents are OUTPUTS of fits; nothing is tuned. PG needs -1/2.
  1. Incompressible point sink            -> expect -2 (continuity)
  2. Compressible sink, log EOS (Bondi)   -> expect -2 (far field)
  3. Elastic center of dilatation         -> expect -2 (displacement)
  (Vortex circulation v_theta = Gamma/2pi r is a topological identity,
   exponent -1 exact; verified numerically in Paper 2 Sec. 6.2.)
Units: c = rho0 = 1, rho_c = e. Runs in seconds on CPU. Saves figure.
"""
import numpy as np
from scipy.optimize import brentq
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

def fit_exp(r, v, lo, hi):
    m = (r > lo) & (r < hi) & (np.abs(v) > 1e-300)
    return np.polyfit(np.log(r[m]), np.log(np.abs(v[m])), 1)[0]

r = np.logspace(np.log10(2.0), np.log10(400.0), 400)

# --- 1. incompressible point sink: 4 pi r^2 v = const ---
v1 = -1.0 / (4 * np.pi * r**2)
p1 = fit_exp(r, v1, 5, 300)

# --- 2. compressible sink, log EOS: Bernoulli + mass conservation ---
# h(rho) = (1/2) ln[2 ln(rho/rho_c) + 3], rho_c = e; h(1) = 0.
mdot = 0.05
def h(rho): return 0.5 * np.log(2 * np.log(rho / np.e) + 3.0)
def F(rho, ri):
    v = mdot / (4 * np.pi * ri**2 * rho)
    return 0.5 * v**2 + h(rho)
rho2 = np.array([brentq(F, 0.62, 1.0, args=(ri,)) for ri in r])  # bracket>e^-1/2 keeps EOS log positive
v2 = mdot / (4 * np.pi * r**2 * rho2)
p2 = fit_exp(r, v2, 5, 300)

# --- 3. elastic center of dilatation: u'' + 2u'/r - 2u/r^2 = 0 ---
N = 20000
rg = np.linspace(2.0, 2000.0, N); dr = rg[1] - rg[0]
A = np.zeros((N, N))                      # tridiagonal assembled sparsely
main = -2.0 / dr**2 - 2.0 / rg**2
up = 1.0 / dr**2 + 1.0 / (rg * dr)
dn = 1.0 / dr**2 - 1.0 / (rg * dr)
u = np.zeros(N); u[0] = 1.0               # Thomas algorithm
cp = np.zeros(N); dp = np.zeros(N)
cp[1] = up[1] / main[1]; dp[1] = (0 - dn[1] * u[0]) / main[1]
for i in range(2, N - 1):
    den = main[i] - dn[i] * cp[i - 1]
    cp[i] = up[i] / den
    dp[i] = (0 - dn[i] * dp[i - 1]) / den
for i in range(N - 2, 0, -1):
    u[i] = dp[i] - cp[i] * u[i + 1]
p3 = fit_exp(rg, u, 5, 300)

print(f"1. incompressible sink : exponent = {p1:+.3f}   (expected -2)")
print(f"2. compressible logEOS : exponent = {p2:+.3f}   (expected -2)")
print(f"3. elastic dilatation  : exponent = {p3:+.3f}   (expected -2)")
print(f"4. vortex circulation  : exponent = -1 exact (topological identity)")
print(f"\nPG target is -1/2: no localized mechanism reaches it.")

fig, ax = plt.subplots(figsize=(7, 5))
ax.loglog(r, np.abs(v1), label=f"incompressible ({p1:+.2f})")
ax.loglog(r, np.abs(v2), label=f"compressible log EOS ({p2:+.2f})")
ax.loglog(rg[rg < 400], np.abs(u[rg < 400]), label=f"elastic u(r) ({p3:+.2f})")
ax.loglog(r, 0.02 * r**-0.5, "r--", label="PG target $r^{-1/2}$")
ax.set_xlabel("r"); ax.set_ylabel("|field|"); ax.legend()
ax.set_title("Localized mechanical sources: far-field exponents")
plt.tight_layout(); plt.savefig("mechanism_exponents.png", dpi=150)
print("saved mechanism_exponents.png")
