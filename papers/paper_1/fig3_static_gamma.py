"""
fig3_static_gamma.py

Regenerates Figure 3 of P1 with the CORRECTED static PPN parameter

    gamma_static(alpha) = (alpha - 1) / (alpha + 1)

replacing the sign-flipped (1-alpha)/(1+alpha).  Deflection factor:

    1 + gamma_static = 2*alpha / (alpha + 1)

Key features marked:
  * pole at alpha = -1   (the logarithmic fluid at background density)
  * gamma = -1 at alpha = 0  (constant c_s => conformally flat => Nordstrom)
  * gamma = 1 (GR) approached only as alpha -> +-infinity, never attained
  * deflection factor vanishes at alpha = 0, consistent with n - 1 = -alpha*eps

Writes fig3_static_gamma.pdf (and .png) to the directory the script is run from.
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

def gamma_static(a):
    return (a - 1.0) / (a + 1.0)

def deflection_factor(a):
    return 2.0 * a / (a + 1.0)

# split domain at the pole
EPS = 1e-3
left  = np.linspace(-4.0, -1.0 - EPS, 2000)
right = np.linspace(-1.0 + EPS, 4.0, 2000)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4))

# ----------------------------------------------------------------- panel (a)
for seg in (left, right):
    ax1.plot(seg, gamma_static(seg), color='#1f5fa8', lw=2.2, zorder=3)

ax1.axvline(-1.0, color='#c0392b', ls=':', lw=1.8, zorder=2)
ax1.axhline(1.0, color='#2e7d32', ls='--', lw=1.5, zorder=2)
ax1.axhline(0.0, color='0.75', lw=0.8, zorder=1)

ax1.plot([0.0], [gamma_static(0.0)], 'o', color='#e67e22',
         ms=8, mec='k', mew=0.7, zorder=5)
ax1.annotate('$\\alpha=0$: Nordstr\u00f6m\n$\\gamma=-1$',
             xy=(0.0, -1.0), xytext=(1.1, -2.35),
             fontsize=9, ha='left',
             arrowprops=dict(arrowstyle='->', lw=1.0, color='0.3'))
ax1.text(-1.06, 3.3, r'pole: $\alpha=-1$' + '\n' + r'(log fluid)',
         color='#c0392b', fontsize=9, ha='right', va='top')
ax1.text(3.85, 1.18, r'GR: $\gamma=1$ (never attained)',
         color='#2e7d32', fontsize=9, ha='right', va='bottom')

ax1.set_xlim(-4, 4)
ax1.set_ylim(-4, 4)
ax1.set_xlabel(r'equation of state exponent $\alpha = d\ln c_s/d\ln\rho$')
ax1.set_ylabel(r'$\gamma_{\mathrm{static}}$')
ax1.set_title(r'(a)  $\gamma_{\mathrm{static}} = (\alpha-1)/(\alpha+1)$',
              fontsize=11)
ax1.grid(alpha=0.25, lw=0.6)

# ----------------------------------------------------------------- panel (b)
for seg in (left, right):
    ax2.plot(seg, deflection_factor(seg), color='#6a3d9a', lw=2.2, zorder=3)

ax2.axvline(-1.0, color='#c0392b', ls=':', lw=1.8, zorder=2)
ax2.axhline(2.0, color='#2e7d32', ls='--', lw=1.5, zorder=2)
ax2.axhline(0.0, color='0.75', lw=0.8, zorder=1)

ax2.plot([0.0], [0.0], 'o', color='#e67e22', ms=8, mec='k', mew=0.7, zorder=5)
ax2.annotate(r'$\alpha=0$: no refractive' + '\n' + r'bending, $1+\gamma=0$',
             xy=(0.0, 0.0), xytext=(1.0, -2.6),
             fontsize=9, ha='left',
             arrowprops=dict(arrowstyle='->', lw=1.0, color='0.3'))
ax2.text(3.85, 2.18, r'GR: $1+\gamma=2$',
         color='#2e7d32', fontsize=9, ha='right', va='bottom')
ax2.text(-1.06, 4.6, r'pole: $\alpha=-1$', color='#c0392b',
         fontsize=9, ha='right', va='top')

ax2.set_xlim(-4, 4)
ax2.set_ylim(-4, 5)
ax2.set_xlabel(r'equation of state exponent $\alpha = d\ln c_s/d\ln\rho$')
ax2.set_ylabel(r'deflection factor $(1+\gamma)$')
ax2.set_title(r'(b)  $1+\gamma_{\mathrm{static}} = 2\alpha/(\alpha+1)$',
              fontsize=11)
ax2.grid(alpha=0.25, lw=0.6)

fig.tight_layout()

outdir = os.getcwd()
for ext in ('pdf', 'png'):
    path = os.path.join(outdir, f'fig3_static_gamma.{ext}')
    fig.savefig(path, dpi=200, bbox_inches='tight')
    print(f'wrote {path}')

# ----------------------------------------------------------------- checks
print('\nnumerical checks:')
print(f'  gamma(0)          = {gamma_static(0.0):+.4f}   (expect -1, Nordstrom)')
print(f'  1+gamma(0)        = {deflection_factor(0.0):+.4f}   (expect 0, no deflection)')
print(f'  gamma(1e6)        = {gamma_static(1e6):+.6f}   (expect -> +1, never attained)')
print(f'  gamma(-1+1e-6)    = {gamma_static(-1+1e-6):+.4e}   (pole)')
print(f'  solutions of gamma=1: none  (alpha-1 = alpha+1 => -1 = 1)')
