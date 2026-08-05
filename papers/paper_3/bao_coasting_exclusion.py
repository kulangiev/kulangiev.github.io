"""
bao_coasting_exclusion.py

Tests linear-coasting cosmology (with and without the secular vacuum drift
that reproduces the Pantheon+ SN Hubble diagram) against DESI 2024 BAO,
r_d marginalized analytically as a free amplitude.

TWO FINDINGS (July 2026):

1. SOUND HORIZON IS NOT DEFINED UNDER COASTING. In LCDM the r_d integral
   INT cs(z)/H(z) dz converges because radiation (H ∝ (1+z)^2) makes the
   integrand fall as (1+z)^-2, predicting r_d ≈ 147 Mpc from b physics.
   Under coasting H ∝ (1+z) the integrand falls only as (1+z)^-1 and the
   integral is LOG-DIVERGENT: r_d = (c/sqrt(3) H0) ln(z_start/z_d) + const,
   an initial-condition parameter, not a prediction. Coasting has no
   radiation era to set the standard ruler.

2. EVEN WITH r_d MARGINALIZED, BAO SHAPE EXCLUDES COASTING. Fitting the
   12 DESI DM/rd, DH/rd, DV/rd points (full covariance), r_d free:
     LCDM            Om=0.294  chi2=12.7 /10
     pure coasting             chi2=83.1 /11   (Dchi2 = +70)
     coasting+drift  k=0.090   chi2=77.5 /10   (Dchi2 = +65)
     coasting+drift  k=0.056   chi2=80.9        (SN-fitted k; Dchi2 = +68)
   The Alcock-Paczynski shape (DM and DH at the same z) fixes the expansion
   history in a way redshift-remapping drift cannot fake. Coasting excluded
   at ~8 sigma. The drift that rescued the SNe cannot rescue BAO.

CONCLUSION: the framework's cosmology must contain genuine acceleration;
a coasting alternative is excluded by BAO. This constrains the (still
open) derivation of a(t) from condensate dynamics: its answer must be
accelerating and LCDM-like, not coasting.

Caveat: drift BAO predictions use redshift remapping + a DH Jacobian on
LCDM distances, not a full coasting perturbation theory; this affects the
third significant figure of Dchi2, not the ~68 exclusion.

Data: DESI 2024 combined BAO (CobayaSampler/bao_data), kept alongside.
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

c=299792.458; H0=68.15

def load():
    rows=[l.split() for l in open('desi_2024_gaussian_bao_ALL_GCcomb_mean.txt')
          if not l.startswith('#')]
    z=np.array([float(r[0]) for r in rows]); val=np.array([float(r[1]) for r in rows])
    kind=[r[2] for r in rows]
    C=np.loadtxt('desi_2024_gaussian_bao_ALL_GCcomb_cov.txt')
    return z,val,kind,np.linalg.inv(C)

def chi_of(z,E): return quad(lambda x: c/(H0*E(x)),0,z,limit=300)[0]
def ze_of(zo,k): return brentq(lambda ze:(1+ze)/(1+k*np.log(1+ze))-(1+zo),
                               zo*0.4, zo*1.6+0.3)

def chi2(model, z,val,kind,Cinv):
    P=[]
    for zo,kd in zip(z,kind):
        DM,DH=model(zo)
        P.append(DM if kd=='DM_over_rs' else DH if kd=='DH_over_rs'
                 else (zo*DM**2*DH)**(1/3))
    P=np.array(P); s=(val@Cinv@P)/(P@Cinv@P); r=val-s*P
    return r@Cinv@r, 1/s

def run():
    z,val,kind,Cinv=load()
    LCDM=lambda Om:(lambda zo:(chi_of(zo,lambda x:np.sqrt(Om*(1+x)**3+1-Om)),
                               c/(H0*np.sqrt(Om*(1+zo)**3+1-Om))))
    r=minimize_scalar(lambda Om: chi2(LCDM(Om),z,val,kind,Cinv)[0],
                      bounds=(0.2,0.5),method='bounded')
    x2,rd=chi2(LCDM(r.x),z,val,kind,Cinv)
    print(f"LCDM   Om={r.x:.3f}  chi2={x2:.1f}  r_d={rd:.1f}")
    coast=lambda zo:(chi_of(zo,lambda x:1+x), c/(H0*(1+zo)))
    x2,rd=chi2(coast,z,val,kind,Cinv); print(f"coasting        chi2={x2:.1f}  r_d={rd:.1f}")
    def drift(k):
        def m(zo):
            ze=ze_of(zo,k); d=k*np.log(1+ze)
            DM=chi_of(ze,lambda x:1+x)
            J=(1/(1+d))*(1-(k)/(1+d))
            return DM,(c/(H0*(1+ze)))/J
        return m
    r=minimize_scalar(lambda k: chi2(drift(k),z,val,kind,Cinv)[0],
                      bounds=(0,0.09),method='bounded')
    x2,rd=chi2(drift(r.x),z,val,kind,Cinv)
    print(f"coasting+drift k={r.x:.4f}  chi2={x2:.1f}  r_d={rd:.1f}")

if __name__=='__main__': run()
