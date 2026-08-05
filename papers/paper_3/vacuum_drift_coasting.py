"""
vacuum_drift_coasting.py

Tests whether linear-coasting expansion (a ∝ t, no acceleration) plus a
secular drift of the vacuum density delta(z) can reproduce the LCDM Type-Ia
Hubble diagram through the framework's derived channels:
  (i)  epoch-dependent atomic frequencies  omega_atom ∝ rho_bar
       (convention A: m = E_GC/c_s^2 with E_GC ∝ rho_bar), giving
       (1+z_obs) = (1+z_emit)/(1+delta_emit);
  (ii) epoch-dependent SN luminosity via M_Ch (same mass scaling).

RESULT (July 2026): a drift delta(z) ≈ 0.024 ln(1+z) — positive (past denser,
matching sink-rarefaction accumulation), max +2.7% at z≈1.5, delta(0.05)=5e-4
(inside local continuity bounds), pole-safe — lands coasting exactly on the
LCDM curve for z ≲ 1.5. The required profile TURNS OVER above z≈1.5
(non-monotonic), so a physical monotone drift can mimic LCDM only up to
z ~ 1.5 and must deviate by ~0.02-0.05 mag beyond: testable against
Pantheon+ high-z binning. Convention B (m = E/c^2) admits no physical
profile. Untested gauntlet: BAO, cosmic chronometers, T(z), CMB refit,
growth of structure.
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

c=299792.458; H0=68.15; Om,OL=0.315,0.685
E_L=lambda z: np.sqrt(Om*(1+z)**3+OL)      # LCDM
E_C=lambda z: (1+z)                         # linear coasting
def chi(z,E): return quad(lambda x: c/(H0*E(x)),0,z,limit=200)[0]
def mu_LCDM(z): return 5*np.log10((1+z)*chi(z,E_L))+25

cs2=lambda d: 1/(1+2*np.log(1+d))
def Lrat(d):
    C2=cs2(d); cs=np.sqrt(C2); G=C2/(1+d); m=(1+d)/C2
    return (cs/G)**1.5/m**2*C2

def resid(ze,d):
    zo=(1+ze)/(1+d)-1
    if zo<=1e-4: return 1e3
    return 5*np.log10((1+zo)*chi(ze,E_C))+25-2.5*np.log10(Lrat(d))-mu_LCDM(zo)

if __name__=='__main__':
    zs=np.array([0.05,0.1,0.2,0.3,0.5,0.8,1.2,1.7,2.3]); ds=[]
    for ze in zs:
        hi=0.05
        while resid(ze,hi)<0 and hi<3.0: hi*=1.6
        ds.append(brentq(lambda x: resid(ze,x),1e-8,hi,xtol=1e-10))
    ds=np.array(ds)
    for ze,d in zip(zs,ds):
        print(f"z={ze:5.2f}  delta={d:+.4f}  dM_lum={-2.5*np.log10(Lrat(d)):+.3f}")
    x=np.log(1+zs); k,b=np.linalg.lstsq(np.vstack([x,np.ones_like(x)]).T,ds,rcond=None)[0]
    print(f"fit delta≈{k:.4f}ln(1+z){b:+.4f}; monotone={np.all(np.diff(ds)>0)}")
