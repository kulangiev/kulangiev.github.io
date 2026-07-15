"""
nonconservative_sink_test.py
Verifies the non-conservative rows of the mechanism table (no-go paper,
Sec. 3): volumetric conversion of condensate, steady state
   (1/r^2) d(r^2 rho0 v)/dr = -Gamma(r),  rho0 = 1.
  A. Gamma proportional to matter density (localized Gaussian)
       -> exterior flow r^-2 (all conversion inside the source)
  B. Gamma proportional to flow energy (kappa * v^2), self-similar branch
       -> v ~ r^-1 (and the generic branch reverts to r^-2)
Neither reaches the PG -1/2; sustaining PG requires Gamma ~ r^{-3/2}
whose volume integral DIVERGES as R^{3/2} (printed at the end).
Exponents are fit outputs. Saves figure. Seconds on CPU.
"""
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

r = np.logspace(np.log10(0.2), np.log10(400), 4000)

# --- A: Gamma ~ matter density, localized (a = 1) ---
a = 1.0
Gam = np.exp(-r**2 / a**2)
F = np.concatenate([[0], np.cumsum(4 * np.pi * r[1:]**2 * Gam[1:] * np.diff(r))])
vA = -F / (4 * np.pi * r**2)
mA = (r > 5) & (r < 300)
pA = np.polyfit(np.log(r[mA]), np.log(np.abs(vA[mA])), 1)[0]

# --- B: Gamma = kappa v^2 (flow-energy sourced) ---
# W = r^2 s (inflow flux):  dW/dr = kappa W^2 / r^2.  Exact solution family:
#   W = 1/(kappa/r - C).  Self-similar C = 0: W = r/kappa -> v ~ r^-1.
#   Generic C < 0: W -> const at large r -> v ~ r^-2 (reverts to monopole).
kappa = 0.5
W_ss = r / kappa                                   # self-similar branch
res = np.max(np.abs(np.gradient(W_ss, r) - kappa * W_ss**2 / r**2))
print(f"   (self-similar branch ODE residual: {res:.1e})")
vB = W_ss / r**2
W_gen = 1.0 / (kappa / r + kappa / r[0])           # C = -kappa/r0
vB_gen = W_gen / r**2
pB_gen = np.polyfit(np.log(r[(r>5)&(r<300)]), np.log(vB_gen[(r>5)&(r<300)]), 1)[0]
pB = np.polyfit(np.log(r[mA]), np.log(np.abs(vB[mA])), 1)[0]

print(f"A. Gamma ~ matter density : exponent = {pA:+.3f}  (expected -2)")
print(f"B. Gamma ~ flow energy    : exponent = {pB:+.3f}  (expected -1, self-similar);"
      f" generic branch = {pB_gen:+.3f} (reverts to -2)")
print("\nWhat PG would need: Gamma(r) = (3/2) rho0 sqrt(2GM) r^{-3/2};")
Rs = np.array([1e1, 1e3, 1e6])
tot = 4 * np.pi * 1.5 * np.sqrt(2) * (2.0 / 1.0) * Rs**1.5 / 1.5
for R, T in zip(Rs, tot):
    print(f"   total conversion within R = {R:8.0f} :  {T:.2e}  (diverges ~ R^1.5)")
print("No finite mass powers a space-filling sink: PG is unreachable.")

fig, ax = plt.subplots(figsize=(7, 5))
ax.loglog(r, np.abs(vA), label=f"Gamma ~ matter ({pA:+.2f})")
ax.loglog(r, np.abs(vB), label=f"Gamma ~ v^2 ({pB:+.2f})")
ax.loglog(r, 0.05 * r**-0.5, "r--", label="PG $r^{-1/2}$")
ax.set_xlabel("r"); ax.set_ylabel("|v|"); ax.legend()
ax.set_title("Non-conservative (conversion) sinks")
plt.tight_layout(); plt.savefig("nonconservative_sink.png", dpi=150)
print("saved nonconservative_sink.png")
