"""
pantheon_coasting_drift_fit.py

Fits three models to the Pantheon+SH0ES Hubble-flow sample (z>0.023,
calibrators excluded, MU_SH0ES with diagonal errors, intercept marginalized):

  1. Flat LCDM (free Om)
  2. Pure linear coasting a ∝ t
  3. Coasting + monotone secular vacuum drift delta(z)=k ln(1+z), acting via
     (i) atomic-frequency shift (1+z_obs)=(1+z_e)/(1+delta), convention A
     (ii) epoch-dependent SN luminosity through M_Ch (m ∝ rho/c_s^2)

RESULT (July 2026, 1371 SNe):
  LCDM            Om=0.350   chi2=590.2
  pure coasting              chi2=666.3   (+76 vs LCDM)
  coasting+drift  k=0.0557   chi2=593.8   (+3.6 vs LCDM, equal params)
  -> SN Hubble diagram cannot distinguish coasting+drift from LCDM.
  Top bin (z=1.5-2.4, n=7): residual -0.151+-0.116 mag, the predicted
  monotone-drift deviation direction, at 1.3 sigma. delta(z=1)=+3.9%.
  Caveats: diagonal errors only (no covariance); indicative, not final.
  Decisive next probe: BAO, with r_d recomputed under coasting (NOT imported).

Data: Pantheon+ release, PantheonPlusSH0ES/DataRelease (Pantheon+SH0ES.dat),
kept alongside as pantheon_plus_sh0es.dat.
"""
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import brentq, minimize_scalar

c=299792.458
def load(path='pantheon_plus_sh0es.dat'):
    raw=open(path).read().split('\n'); hdr=raw[0].split()
    ix={k:hdr.index(k) for k in ('zHD','MU_SH0ES','MU_SH0ES_ERR_DIAG','IS_CALIBRATOR')}
    rows=[r.split() for r in raw[1:] if r.strip()]
    z=np.array([float(r[ix['zHD']]) for r in rows])
    mu=np.array([float(r[ix['MU_SH0ES']]) for r in rows])
    er=np.array([float(r[ix['MU_SH0ES_ERR_DIAG']]) for r in rows])
    cal=np.array([int(r[ix['IS_CALIBRATOR']]) for r in rows])
    s=(z>0.023)&(cal==0); return z[s],mu[s],er[s]

zg=np.linspace(1e-4,2.4,600)
def chi_grid(E): return cumulative_trapezoid(c/E(zg),zg,initial=0)
cs2=lambda d: 1/(1+2*np.log(1+d))
def Lrat(d):
    C2=cs2(d); csv=np.sqrt(C2); G=C2/(1+d); m=(1+d)/C2
    return (csv/G)**1.5/m**2*C2

def run():
    z,mu,er=load(); w=1/er**2
    def chi2_of(m_mod):
        off=np.sum(w*(mu-m_mod))/np.sum(w)
        return np.sum(w*(mu-m_mod-off)**2)
    r=minimize_scalar(lambda Om: chi2_of(5*np.log10((1+z)*np.interp(z,zg,
        chi_grid(lambda x: np.sqrt(Om*(1+x)**3+1-Om))))),bounds=(0.1,0.6),method='bounded')
    print(f"LCDM Om={r.x:.3f} chi2={r.fun:.1f}")
    chiC=chi_grid(lambda x:(1+x))
    print(f"coasting chi2={chi2_of(5*np.log10((1+z)*np.interp(z,zg,chiC))):.1f}")
    def dchi2(k):
        zes=np.array([brentq(lambda ze:(1+ze)/(1+k*np.log(1+ze))-(1+x),x*0.5,x*1.5+0.2) for x in z])
        d=k*np.log(1+zes)
        return chi2_of(5*np.log10((1+z)*np.interp(zes,zg,chiC))-2.5*np.log10(Lrat(d)))
    r=minimize_scalar(dchi2,bounds=(0.0,0.08),method='bounded')
    print(f"coasting+drift k={r.x:.4f} chi2={r.fun:.1f}")

if __name__=='__main__': run()
