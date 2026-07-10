"""
pg_convergence_test.py  (production-solver version)
=======================================================================
Wraps the EXACT Paper-2 Sec 6.3 solver (pg_distributed_sink_final.py)
in a convergence + boundary-sensitivity loop, for reviewer point 3.

Identical dynamics to production: RK3, artificial viscosity nu=0.005*dr,
dt=0.25*dr/c_s, log-pressure, Dirichlet clamps at 2%/95%, distributed
sink. Only Nr and r_max change between runs.

  PART A: Case-2 relaxation at Nr = 2048, 4096, 8192  (r in [5,400])
          -> slope of log|v| vs log r, final mean |v/v_PG-1| %
  PART B: Case-2 at r_max = 200, 400, 800 (dr fixed ~0.0964)
          -> final max|delta rho| (boundary-placement sensitivity)

Saves fig_convergence.png. TEST_MODE=True for a fast shakedown.
=======================================================================
"""
import torch, numpy as np, time
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"Running on: {device}")
if device.type == 'cuda':
    print(f"GPU: {torch.cuda.get_device_name()}")

TEST_MODE = False
GM = 1.0; rho_0 = 1.0; c_s0 = 1.0
rho_c = np.e * rho_0


def run_case2(Nr, r_min, r_max, n_steps):
    """EXACT production solver, Case 2 only. Returns (slope, v_err%, max|drho|)."""
    dr = (r_max - r_min) / Nr
    dt = 0.25 * dr / c_s0
    nu = 0.005 * dr
    r = torch.linspace(r_min + dr/2, r_max - dr/2, Nr,
                       device=device, dtype=torch.float64)
    v_PG = -torch.sqrt(2*GM/r)
    rho_PG = rho_0*torch.ones_like(r)
    g_grav = -GM/r**2
    div_v_PG = -(3.0/2.0)*torch.sqrt(2*GM/r**3)
    S_distributed = -rho_0*div_v_PG

    def cs2(rho):
        return 1.0/(2.0*torch.log(rho.clamp(min=1e-6)/rho_c) + 3.0).clamp(min=0.1)
    def ddr(f):
        df = torch.zeros_like(f)
        df[1:-1] = (f[2:]-f[:-2])/(2*dr)
        df[0] = (f[1]-f[0])/dr; df[-1] = (f[-1]-f[-2])/dr
        return df
    def d2dr2(f):
        d2 = torch.zeros_like(f)
        d2[1:-1] = (f[2:]-2*f[1:-1]+f[:-2])/dr**2
        return d2
    def rhs(rho_cur, v_cur):
        rho_safe = rho_cur.clamp(min=1e-4)
        flux = r**2*rho_safe*v_cur
        drho = -ddr(flux)/r**2 - S_distributed
        dv = -v_cur*ddr(v_cur) - cs2(rho_safe)*ddr(torch.log(rho_safe)) \
             + g_grav + nu*d2dr2(v_cur)
        return drho, dv

    bnd_outer = int(0.95*Nr); bnd_inner = int(0.02*Nr)
    valid = (r > r_min+10) & (r < r_max-30)
    rho_cur = rho_PG.clone()
    v_cur = v_PG*(1 + 0.20*torch.sin(2*np.pi*r/50.0))

    for step in range(n_steps):
        d1r, d1v = rhs(rho_cur, v_cur)
        rho1 = (rho_cur+dt*d1r).clamp(min=1e-4); v1 = v_cur+dt*d1v
        d2r, d2v = rhs(rho1, v1)
        rho2 = (0.75*rho_cur+0.25*(rho1+dt*d2r)).clamp(min=1e-4)
        v2 = 0.75*v_cur+0.25*(v1+dt*d2v)
        d3r, d3v = rhs(rho2, v2)
        rho_cur = ((1/3)*rho_cur+(2/3)*(rho2+dt*d3r)).clamp(min=1e-4)
        v_cur = (1/3)*v_cur+(2/3)*(v2+dt*d3v)
        rho_cur[bnd_outer:] = rho_PG[bnd_outer:]; v_cur[bnd_outer:] = v_PG[bnd_outer:]
        rho_cur[:bnd_inner] = rho_PG[:bnd_inner]; v_cur[:bnd_inner] = v_PG[:bnd_inner]
        if torch.isnan(rho_cur).any() or torch.isnan(v_cur).any():
            return float('nan'), float('nan'), float('nan')

    rn = r.cpu().numpy(); vn = -v_cur.cpu().numpy()
    m = (rn > 20) & (rn < r_max-50) & (vn > 0.005) & (rn > r_min+10)
    slope = np.polyfit(np.log10(rn[m]), np.log10(vn[m]), 1)[0]
    ve = (v_cur[valid]/v_PG[valid]-1.0).abs().mean().item()*100
    drho = (rho_cur[valid]-1.0).abs().max().item()
    return slope, ve, drho


t0 = time.time()
N_STEPS = 200000 if not TEST_MODE else 4000

print("\n=== PART A: grid-resolution convergence (r in [5,400]) ===")
print(f"{'Nr':>6} {'slope':>10} {'final|v/vPG-1|%':>18} {'max|drho|':>12}")
resA = []
for Nr in ([1024, 2048] if TEST_MODE else [2048, 4096, 8192]):
    sl, ve, dr_ = run_case2(Nr, 5.0, 400.0, N_STEPS)
    resA.append((Nr, sl, ve, dr_))
    print(f"{Nr:>6} {sl:>10.4f} {ve:>18.4f} {dr_:>12.2e}  (wall {time.time()-t0:.0f}s)")

print("\n=== PART B: boundary sensitivity (dr fixed ~0.0964) ===")
print(f"{'r_max':>6} {'Nr':>6} {'final max|drho|':>16} {'slope':>10}")
resB = []
base_dr = (400.0-5.0)/4096
for rmax in ([200.0, 400.0] if TEST_MODE else [200.0, 400.0, 800.0]):
    Nr = int(round((rmax-5.0)/base_dr))
    sl, ve, dr_ = run_case2(Nr, 5.0, rmax, N_STEPS)
    resB.append((rmax, Nr, dr_, sl))
    print(f"{rmax:>6.0f} {Nr:>6} {dr_:>16.2e} {sl:>10.4f}  (wall {time.time()-t0:.0f}s)")

fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
Ns=[a[0] for a in resA]; sls=[a[1] for a in resA]; ves=[a[2] for a in resA]
ax[0].plot(Ns, sls, 'o-'); ax[0].axhline(-0.5, ls='--', color='r', label='PG: -0.500')
ax[0].set_xscale('log', base=2); ax[0].set_xlabel('$N_r$'); ax[0].set_ylabel('slope')
ax[0].legend(); ax[0].set_title('Slope convergence')
ax[1].plot(Ns, ves, 's-', color='C1'); ax[1].set_xscale('log', base=2)
ax[1].set_xlabel('$N_r$'); ax[1].set_ylabel('final mean $|v/v_{PG}-1|$ (%)')
ax[1].set_title('Velocity-error convergence')
plt.tight_layout(); plt.savefig('fig_convergence.png', dpi=150); plt.close()

print("\n=== SUMMARY (paste-ready) ===")
print("PART A  Nr:", [a[0] for a in resA],
      " slopes:", [f"{a[1]:.4f}" for a in resA],
      " v_err%:", [f"{a[2]:.4f}" for a in resA])
print("PART B  r_max:", [b[0] for b in resB],
      " max|drho|:", [f"{b[2]:.2e}" for b in resB])
print(f"Total wall: {time.time()-t0:.0f}s")
