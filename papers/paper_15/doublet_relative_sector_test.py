"""
doublet_relative_sector_test.py
=======================================================================
TEST 2 (two-component / doublet condensate): does the internal gapless
divergence-capable channel -- the RELATIVE density of a U(2) doublet --
realize a long-range tail nonlinearly, and what force does it mediate?

Analytic gate (pre-registered, sympy-verified):
  branches about the log background: total phase (gapless, c), total
  amplitude (gapped, Planck), RELATIVE branch omega^2 =
  k^2(hbar^2 k^2 + 2 kappa m rho0)/(4 m^2):
    kappa = 0 (SU(2) point) : gapless, static kernel ~ 1/k^2 -> 1/r tail
    kappa > 0               : screened at xi_rel = hbar/sqrt(2 kappa m rho0)

DECISION TREE (pre-registered -- do not bend after the run):
  A. Single polarized blob, kappa = 0: fitted tail exponent of
     |delta rho_rel|(r) = -1.0  => the gapless divergent channel exists
     nonlinearly (first realization of the no-go prescription's object).
  B. Pair runs, kappa = 0: sign of the interaction energy E_int(d):
       like-polarized REPEL, opposite ATTRACT, |E_int| ~ 1/d
         => the relative sector mediates a CHARGE-like force (a second
            electromagnetism), NOT gravity; the exclusion map extends.
       like-polarized ATTRACT  => genuine surprise: STOP and report;
            the gravity question reopens.
  C. kappa > 0 single blob: Yukawa range fit vs predicted xi_rel
     (internal gap<->sound-speed identity check).
  D. Regardless of A-C, the EP wall stands analytically: the relative
     charge is a NUMBER difference and E/N = e_n - b ln N (scale
     anomaly); this run does not and cannot lift it.

Method: direct energy minimization (Adam on a_i = sqrt(rho_i), GPU),
NOT nonrelativistic dynamics -- the uniform nonrel log background is
modulationally unstable (established); the total sector is therefore
modeled by its stable relativistic compressibility (harmonic about
rho0 with unit sound speed), which is the physics that survives
coarse-graining; the relative-sector physics under test is independent
of the total sector's microscopic form. Sources are DIRICHLET-pinned
polarized regions (rho_1, rho_2 frozen inside r < a_src), not external
potentials -- an external +/-U would smuggle in a linear source
coupling and beg the Adler question.

Units: hbar = m = rho0 = 1, quantum-pressure coefficient q = 1.
Runtime: ~10-15 min total on a T4 (7 minimizations, 128^3).
Figures: doublet_tail.png, doublet_force.png
=======================================================================
"""
import torch, time
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"device: {dev}" + (f" ({torch.cuda.get_device_name()})" if dev.type=="cuda" else ""))

# ---------------- parameters ----------------
N, L = 128, 64.0
dx = L / N
rho0, q = 1.0, 1.0
a_src, P_src = 3.0, 0.20          # source radius; polarization amplitude
KAPPAS = {"symmetric": 0.0, "asymmetric": 0.02}
xi_pred = 1.0 / np.sqrt(2 * KAPPAS["asymmetric"] * rho0)   # hbar/sqrt(2 kappa m rho0)
SEPS = [12.0, 18.0, 24.0]
ITERS, LR = 4000, 3e-3
print(f"grid {N}^3, dx={dx}, source a={a_src}, P={P_src}, xi_pred(kappa>0)={xi_pred:.2f}")

x = (torch.arange(N, device=dev, dtype=torch.float64) - N//2) * dx
X, Y, Z = torch.meshgrid(x, x, x, indexing="ij")

def grad_energy_density(a):
    gx = (torch.roll(a,-1,0)-torch.roll(a,1,0))/(2*dx)
    gy = (torch.roll(a,-1,1)-torch.roll(a,1,1))/(2*dx)
    gz = (torch.roll(a,-1,2)-torch.roll(a,1,2))/(2*dx)
    return 0.5*q*(gx**2+gy**2+gz**2)

def total_energy(a1, a2, kappa):
    r1, r2 = a1**2, a2**2
    e = grad_energy_density(a1) + grad_energy_density(a2)
    e = e + 0.5*(r1+r2-rho0)**2 + 0.5*kappa*(r1-r2)**2
    return e.sum()*dx**3

def make_masks(centers):
    m = torch.zeros_like(X, dtype=torch.bool)
    for (cx,cy,cz) in centers:
        m |= ((X-cx)**2+(Y-cy)**2+(Z-cz)**2) < a_src**2
    return m

def relax(centers, signs, kappa, tag):
    """Dirichlet-pinned polarized blobs at 'centers' with polarization
    sign s in 'signs'; minimize E over the exterior."""
    a1 = torch.sqrt(torch.full_like(X, rho0/2))
    a2 = a1.clone()
    pin = make_masks(centers)
    p1 = torch.full_like(X, rho0/2); p2 = torch.full_like(X, rho0/2)
    for (c, s) in zip(centers, signs):
        m = ((X-c[0])**2+(Y-c[1])**2+(Z-c[2])**2) < a_src**2
        p1[m] = rho0/2 + s*P_src; p2[m] = rho0/2 - s*P_src
    a1 = torch.where(pin, torch.sqrt(p1), a1).requires_grad_(True)
    a2 = torch.where(pin, torch.sqrt(p2), a2).requires_grad_(True)
    opt = torch.optim.Adam([a1, a2], lr=LR)
    t0 = time.time()
    for it in range(ITERS):
        opt.zero_grad()
        E = total_energy(a1, a2, kappa)
        E.backward()
        a1.grad[pin] = 0; a2.grad[pin] = 0        # Dirichlet pins
        # clamp boundary shells to background
        for g, a in ((a1.grad, a1), (a2.grad, a2)):
            g[0,:,:]=g[-1,:,:]=g[:,0,:]=g[:,-1,:]=g[:,:,0]=g[:,:,-1]=0
        opt.step()
        with torch.no_grad():
            a1.clamp_(min=1e-6); a2.clamp_(min=1e-6)
        if it % 1000 == 0:
            print(f"  [{tag}] iter {it:5d}  E={E.item():+.8f}  wall={time.time()-t0:.0f}s")
    return a1.detach(), a2.detach(), total_energy(a1.detach(), a2.detach(), kappa).item()

def radial_profile(f, rmax=28.0, nb=90):
    R = torch.sqrt(X**2+Y**2+Z**2)
    idx = torch.clamp((R/rmax*nb).long(), max=nb-1)
    s = torch.zeros(nb, dtype=torch.float64, device=dev)
    c = torch.zeros(nb, dtype=torch.float64, device=dev)
    s.scatter_add_(0, idx.flatten(), f.flatten())
    c.scatter_add_(0, idx.flatten(), torch.ones_like(f.flatten()))
    r = (np.arange(nb)+0.5)*rmax/nb
    return r, (s/torch.clamp(c,min=1)).cpu().numpy()

# ---------------- A + C: single-blob tails ----------------
tails = {}
for name, kap in KAPPAS.items():
    a1, a2, _ = relax([(0.,0.,0.)], [+1], kap, f"single/{name}")
    r, prof = radial_profile(a1**2 - a2**2)
    tails[name] = (r, prof)
print("\n" + "="*60)
r, prof = tails["symmetric"]
m = (r > a_src+2) & (r < 22) & (prof > 1e-12)
p_sym = np.polyfit(np.log(r[m]), np.log(prof[m]), 1)[0]
print(f"A. kappa=0 tail exponent = {p_sym:+.3f}   (pre-registered: -1.0)")
r2, prof2 = tails["asymmetric"]
m2 = (r2 > a_src+2) & (r2 < 20) & (prof2 > 1e-14)
kfit = -np.polyfit(r2[m2], np.log(np.abs(prof2[m2])*r2[m2]), 1)[0]
print(f"C. kappa>0 Yukawa rate = {kfit:.3f}  -> xi_fit = {1/kfit:.2f}  "
      f"vs xi_pred = {xi_pred:.2f}")

# ---------------- B: pair interaction, kappa = 0 ----------------
print("\n" + "="*60)
_,_,E_single = relax([(0.,0.,0.)], [+1], 0.0, "ref/single")
_,_,E_vac    = relax([], [], 0.0, "ref/vacuum")
res = {"like": [], "opposite": []}
for d in SEPS:
    for lbl, sgn in (("like", +1), ("opposite", -1)):
        _,_,E2 = relax([(-d/2,0.,0.),(+d/2,0.,0.)], [+1, sgn], 0.0, f"pair/{lbl}/d={d}")
        res[lbl].append(E2 - 2*E_single + E_vac)
        print(f"B. d={d:5.1f}  {lbl:8s}: E_int = {res[lbl][-1]:+.6e}")
print("\nSIGN READOUT (pre-registered): like>0 & opposite<0 with |E|~1/d")
print(" => charge-like mediator (second electromagnetism), NOT gravity.")
print(" like<0 (attraction) => STOP AND REPORT: the gravity question reopens.")

for lbl in res:
    pfit = np.polyfit(np.log(SEPS), np.log(np.abs(res[lbl])), 1)[0]
    print(f"   {lbl:8s}: |E_int| ~ d^{pfit:+.2f}   signs: "
          f"{['+' if e>0 else '-' for e in res[lbl]]}")

fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
ax[0].loglog(r[m], prof[m], "o", ms=3, label=f"kappa=0 (slope {p_sym:+.2f})")
ax[0].loglog(r[m], prof[m][0]*(r[m]/r[m][0])**-1, "r--", label="1/r")
ax[0].semilogy(r2[m2], np.abs(prof2[m2]), "s", ms=3, label="kappa>0 (Yukawa)")
ax[0].set_xlabel("r"); ax[0].set_ylabel(r"$\delta\rho_{rel}$"); ax[0].legend()
ax[0].set_title("Relative-sector tails")
for lbl, mk in (("like","o"),("opposite","s")):
    ax[1].plot(SEPS, res[lbl], mk+"-", label=lbl)
ax[1].axhline(0, color="k", lw=0.5)
ax[1].set_xlabel("separation d"); ax[1].set_ylabel(r"$E_{int}(d)$"); ax[1].legend()
ax[1].set_title("Pair interaction (sign = the verdict)")
plt.tight_layout(); plt.savefig("doublet_force.png", dpi=150)
r_, p_ = tails["symmetric"]
plt.figure(figsize=(6,4.5)); plt.loglog(r_, np.abs(p_)+1e-16)
plt.xlabel("r"); plt.ylabel(r"$|\delta\rho_{rel}|$"); plt.title("single blob, kappa=0")
plt.tight_layout(); plt.savefig("doublet_tail.png", dpi=150)
print("saved doublet_tail.png, doublet_force.png")
