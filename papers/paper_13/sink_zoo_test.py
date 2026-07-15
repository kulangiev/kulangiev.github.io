"""
sink_zoo_test.py
Verifies the superposition rows of the mechanism table (no-go paper,
Sec. 3): a zoo of N sinks/anti-sinks of both signs, randomly clustered.
Superposition creates no new exponents:
  charged net (sum q != 0) -> RMS radial flow ~ r^-2 (monopole)
  neutral net (sum q  = 0) -> RMS radial flow ~ r^-3 (dipole residual)
Exponents are fit outputs. Saves figure. Seconds on CPU.
"""
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
Nsink, a = 24, 1.0
pos = rng.normal(0, a / 2, (Nsink, 3))

def rms_vr(charges, radii, ndir=4000):
    out = []
    for R in radii:
        n = rng.normal(size=(ndir, 3)); n /= np.linalg.norm(n, axis=1)[:, None]
        pts = R * n
        vr = np.zeros(ndir)
        for q, p in zip(charges, pos):
            d = pts - p
            dist = np.linalg.norm(d, axis=1)
            vr += q * np.einsum('ij,ij->i', d, n) / (4 * np.pi * dist**3)
        out.append(np.sqrt(np.mean(vr**2)))
    return np.array(out)

radii = np.logspace(np.log10(6), np.log10(200), 25)
q_charged = np.abs(rng.normal(1, 0.3, Nsink))          # all one sign
q_neutral = q_charged.copy()
q_neutral[Nsink // 2:] = -q_neutral[Nsink // 2:] * (q_charged[:Nsink // 2].sum()
                                                    / q_charged[Nsink // 2:].sum())
vc = rms_vr(q_charged, radii)
vn = rms_vr(q_neutral, radii)
pc = np.polyfit(np.log(radii), np.log(vc), 1)[0]
pn = np.polyfit(np.log(radii), np.log(vn), 1)[0]
print(f"charged zoo (sum q = {q_charged.sum():+.2f}) : exponent = {pc:+.3f}  (expected -2)")
print(f"neutral zoo (sum q = {q_neutral.sum():+.1e}) : exponent = {pn:+.3f}  (expected -3)")
print("Superposition goes STEEPER, never toward the PG -1/2.")

fig, ax = plt.subplots(figsize=(7, 5))
ax.loglog(radii, vc, "o-", label=f"charged ({pc:+.2f})")
ax.loglog(radii, vn, "s-", label=f"neutral ({pn:+.2f})")
ax.loglog(radii, vc[0] * (radii / radii[0])**-0.5, "r--", label="PG $r^{-1/2}$")
ax.set_xlabel("r"); ax.set_ylabel("RMS $v_r$"); ax.legend()
ax.set_title("Sink/anti-sink superposition zoo")
plt.tight_layout(); plt.savefig("sink_zoo.png", dpi=150)
print("saved sink_zoo.png")
