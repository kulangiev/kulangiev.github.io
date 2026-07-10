"""
pg_transient_front_test.py
=======================================================================
Tests the ONE dynamical loophole left open by the Helmholtz-gap no-go
theorem (paper_nogo_v1, Sec. Theorem/scope): a genuinely TIME-DEPENDENT
collapse -- an outward-expanding infall front R(t), inside which the
condensate free-falls (PG-like), outside which it is undisturbed.

Two experiments, run sequentially:

  EXPERIMENT A -- "transience as sourcing" (control, no gravity):
    Uniform medium at rest; at t=0 a central extraction is switched on
    (inner boundary withdraws condensate at fixed subsonic speed).
    The disturbance propagates outward causally. QUESTION: does the flow
    behind the front carry any exponent besides the steady monopole
    r^-2? Pre-registered expectation: r^-2 (transience alone does not
    produce PG; it just establishes the monopole causally).

  EXPERIMENT B -- "expanding-front free-fall configuration":
    Uniform medium at rest; at t=0 the gravitational acceleration
    g = -GM/r^2 is switched on (imposed, as in Paper 2 Sec. 6.3 -- this
    tests the CONFIGURATION, not the sourcing; the driver problem is
    outside this test's scope by construction). No sink anywhere; the
    inner boundary absorbs whatever arrives (zero-gradient).
    QUESTIONS:
      (i)   Does an interior PG-like region (v ~ r^-1/2) develop behind
            an outward-moving front?
      (ii)  How fast does the front move (vs c_s = c)?
      (iii) Density accumulation: continuity with v ~ r^-1/2 forces
            d(rho)/dt = (3/2) A rho0 r^-3/2 > 0. Does the pile-up build
            a pressure gradient that QUENCHES the inflow toward the
            hydrostatic static state (v -> 0, drho/rho0 -> +U), i.e.
            exactly the alpha = -1 pathological static configuration?
      (iv)  If it quenches: the quench timescale. If it persists: the
            front trajectory R(t) = the "age/extent" signature.

All exponents are OUTPUTS. Nothing is tuned to produce -1/2 or -2.

Solver: the production architecture from pg_distributed_sink_final.py
(3rd-order TVD RK, artificial viscosity nu = 0.005*dr, log-EOS pressure
in ln-rho form, double precision). Units: hbar=m=b=rho0=1, c_s(rho0)=c=1,
GM=1, rho_c = e.

Outputs: progress lines during the run; two figures saved to disk
(transient_expA.png, transient_expB.png); a final interpretation block.
Runtime: ~10-15 min total on a Colab T4.
=======================================================================
"""
import torch
import numpy as np
import time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Running on: {device}")
if device.type == "cuda":
    print(f"GPU: {torch.cuda.get_device_name()}")

# =====================================================================
# Parameters (shared)
# =====================================================================
GM     = 1.0
rho_0  = 1.0
c_s0   = 1.0
rho_c  = np.e * rho_0

r_min, r_max = 5.0, 800.0        # large domain so the front has room
Nr      = 8000                    # dr ~ 0.1 (production resolution)
dr      = (r_max - r_min) / Nr
dt      = 0.25 * dr / c_s0        # CFL 0.25, as production
T_total = 700.0                   # front must NOT reach r_max (= 795/c)
n_steps = int(T_total / dt)
save_every = 2000
nu      = 0.005 * dr              # production artificial viscosity

V_FRONT_THRESH = 1.0e-3           # |v| threshold defining the front
SNAP_TIMES = [50.0, 150.0, 300.0, 500.0, 690.0]

print(f"grid Nr={Nr}, dr={dr:.4f}, dt={dt:.5f}, steps={n_steps}, T={T_total}")

r = torch.linspace(r_min + dr/2, r_max - dr/2, Nr,
                   device=device, dtype=torch.float64)
v_PG   = -torch.sqrt(2*GM/r)                       # reference profile
g_grav = -GM / r**2

def cs2(rho):
    val = 2.0*torch.log(rho.clamp(min=1e-6)/rho_c) + 3.0
    return 1.0 / val.clamp(min=0.1)

def ddr(f):
    df = torch.zeros_like(f)
    df[1:-1] = (f[2:] - f[:-2]) / (2*dr)
    df[0]  = (f[1] - f[0]) / dr
    df[-1] = (f[-1] - f[-2]) / dr
    return df

def d2dr2(f):
    d2 = torch.zeros_like(f)
    d2[1:-1] = (f[2:] - 2*f[1:-1] + f[:-2]) / dr**2
    return d2

def rhs(rho_cur, v_cur, gravity_on):
    rho_safe = rho_cur.clamp(min=1e-4)
    flux = r**2 * rho_safe * v_cur
    drho = -ddr(flux) / r**2
    dv = (-v_cur*ddr(v_cur)
          - cs2(rho_safe)*ddr(torch.log(rho_safe))
          + nu*d2dr2(v_cur))
    if gravity_on:
        dv = dv + g_grav
    return drho, dv

def fit_exponent(rn, vn, lo, hi):
    m = (rn > lo) & (rn < hi) & (np.abs(vn) > 1e-8)
    if m.sum() < 20:
        return float("nan")
    return np.polyfit(np.log(rn[m]), np.log(np.abs(vn[m])), 1)[0]

def run_experiment(name, gravity_on, sink_speed):
    """sink_speed > 0: inner boundary withdraws at fixed |v| (Exp A).
       sink_speed = None: inner boundary is zero-gradient absorbing (Exp B)."""
    print("\n" + "="*62)
    print(f"EXPERIMENT {name}: gravity={'ON' if gravity_on else 'off'}, "
          f"inner boundary={'piston v=-%.2f' % sink_speed if sink_speed else 'absorbing (zero-gradient)'}")
    print("="*62)

    rho_cur = rho_0 * torch.ones_like(r)
    v_cur   = torch.zeros_like(r)

    rn = r.cpu().numpy()
    hist = {"t": [], "R_front": [], "p_exp": [], "max_drho": [],
            "min_drho": [], "v_err_pg": [], "v_at50": []}
    snaps, snap_idx = [], 0
    t0 = time.time()

    for step in range(n_steps):
        t = step * dt
        # --- RK3 (production form) ---
        d1r, d1v = rhs(rho_cur, v_cur, gravity_on)
        rho1 = (rho_cur + dt*d1r).clamp(min=1e-4); v1 = v_cur + dt*d1v
        d2r, d2v = rhs(rho1, v1, gravity_on)
        rho2 = (0.75*rho_cur + 0.25*(rho1 + dt*d2r)).clamp(min=1e-4)
        v2   = 0.75*v_cur + 0.25*(v1 + dt*d2v)
        d3r, d3v = rhs(rho2, v2, gravity_on)
        rho_cur = ((1/3)*rho_cur + (2/3)*(rho2 + dt*d3r)).clamp(min=1e-4)
        v_cur   = (1/3)*v_cur + (2/3)*(v2 + dt*d3v)

        # --- boundaries ---
        # inner: absorbing zero-gradient; Exp A additionally imposes piston
        rho_cur[0] = rho_cur[1]
        v_cur[0]   = v_cur[1] if sink_speed is None else -abs(sink_speed)
        # outer: undisturbed medium (front must not arrive; T chosen so)
        rho_cur[-1] = rho_0
        v_cur[-1]   = 0.0

        if not torch.isfinite(v_cur).all():
            print(f"  DIVERGED at step {step}, t={t:.1f} -- report and stop")
            break

        if step % save_every == 0:
            vn   = v_cur.cpu().numpy()
            dr_n = (rho_cur.cpu().numpy() - rho_0) / rho_0
            moving = np.abs(vn) > V_FRONT_THRESH
            Rf = rn[moving].max() if moving.any() else rn[0]
            p  = fit_exponent(rn, vn, r_min + 15.0, 0.7*Rf) if Rf > r_min + 50 else float("nan")
            # PG comparison in a fixed interior window [10, 50]
            w = (rn > 10) & (rn < 50)
            vpg = v_PG.cpu().numpy()
            verr = (np.abs(vn[w]/vpg[w] - 1.0)).mean()*100 if moving[w].any() else float("nan")
            hist["t"].append(t); hist["R_front"].append(Rf)
            hist["p_exp"].append(p)
            hist["max_drho"].append(dr_n.max()); hist["min_drho"].append(dr_n.min())
            hist["v_err_pg"].append(verr)
            i50 = np.argmin(np.abs(rn - 50.0)); hist["v_at50"].append(vn[i50])
            if step % (save_every*5) == 0:
                print(f"  t={t:7.1f}  R_front={Rf:6.1f} (c*t={t:6.1f})  "
                      f"p={p:+.3f}  max|drho|={max(abs(dr_n.max()),abs(dr_n.min())):.2e}  "
                      f"vPG_err={verr:6.2f}%  wall={time.time()-t0:.0f}s")
        if snap_idx < len(SNAP_TIMES) and t >= SNAP_TIMES[snap_idx]:
            snaps.append({"t": t, "v": v_cur.cpu().numpy().copy(),
                          "rho": rho_cur.cpu().numpy().copy()})
            snap_idx += 1

    return rn, hist, snaps

# =====================================================================
# Run both experiments
# =====================================================================
rnA, histA, snapsA = run_experiment("A (control: transience alone)",
                                    gravity_on=False, sink_speed=0.10)
rnB, histB, snapsB = run_experiment("B (expanding-front free fall)",
                                    gravity_on=True, sink_speed=None)

# =====================================================================
# Figures
# =====================================================================
def make_figure(rn, hist, snaps, title, fname, show_pg):
    fig, ax = plt.subplots(2, 3, figsize=(16, 9))
    fig.suptitle(title, fontsize=14, fontweight="bold")
    # velocity snapshots
    a = ax[0, 0]
    for s in snaps:
        a.loglog(rn, np.abs(s["v"]) + 1e-12, label=f"t={s['t']:.0f}")
    if show_pg:
        a.loglog(rn, np.sqrt(2*GM/rn), "r--", alpha=0.6, label=r"PG $r^{-1/2}$")
    a.loglog(rn, 0.1*(rn/rn[0])**-2.0, "k:", alpha=0.6, label=r"$r^{-2}$ ref")
    a.set_ylim(1e-6, 2); a.set_xlabel("r"); a.set_ylabel("|v|")
    a.set_title("velocity profiles"); a.legend(fontsize=8)
    # density snapshots
    a = ax[0, 1]
    for s in snaps:
        a.semilogx(rn, s["rho"]/rho_0 - 1.0, label=f"t={s['t']:.0f}")
    a.set_xlabel("r"); a.set_ylabel(r"$\delta\rho/\rho_0$")
    a.set_title("density deviation"); a.legend(fontsize=8)
    # front trajectory
    a = ax[0, 2]
    a.plot(hist["t"], hist["R_front"], "o-", ms=3, label="R_front(t)")
    a.plot(hist["t"], np.array(hist["t"]) + r_min, "r--", alpha=0.6,
           label=r"$r_{min} + c\,t$")
    a.set_xlabel("t"); a.set_ylabel("R"); a.set_title("front trajectory")
    a.legend(fontsize=8)
    # exponent vs time
    a = ax[1, 0]
    a.plot(hist["t"], hist["p_exp"], "o-", ms=3)
    a.axhline(-0.5, color="r", ls="--", alpha=0.6, label="PG -0.5")
    a.axhline(-2.0, color="k", ls=":", alpha=0.6, label="monopole -2")
    a.set_xlabel("t"); a.set_ylabel("fit exponent p(t)")
    a.set_title("|v| power law behind front"); a.legend(fontsize=8)
    a.set_ylim(-3, 0.5)
    # density extrema vs time
    a = ax[1, 1]
    a.semilogy(hist["t"], np.abs(np.array(hist["max_drho"])) + 1e-12,
               label=r"max $\delta\rho/\rho_0$")
    a.semilogy(hist["t"], np.abs(np.array(hist["min_drho"])) + 1e-12,
               label=r"|min| $\delta\rho/\rho_0$")
    a.set_xlabel("t"); a.set_title("density accumulation"); a.legend(fontsize=8)
    # inflow speed at r=50 vs time (quench diagnostic)
    a = ax[1, 2]
    a.plot(hist["t"], np.abs(np.array(hist["v_at50"])), "o-", ms=3,
           label="|v(r=50,t)|")
    if show_pg:
        a.axhline(np.sqrt(2*GM/50.0), color="r", ls="--", alpha=0.6,
                  label="PG value at r=50")
    a.set_xlabel("t"); a.set_title("inflow at r=50 (growth vs quench)")
    a.legend(fontsize=8)
    plt.tight_layout()
    plt.savefig(fname, dpi=150, facecolor="white")
    print(f"saved {fname}")

make_figure(rnA, histA, snapsA,
            "Experiment A: central extraction, no gravity (control)",
            "transient_expA.png", show_pg=False)
make_figure(rnB, histB, snapsB,
            "Experiment B: imposed gravity, no sink (expanding-front free fall)",
            "transient_expB.png", show_pg=True)

# =====================================================================
# Summary / interpretation
# =====================================================================
def last_valid(x):
    x = [v for v in x if np.isfinite(v)]
    return x[-1] if x else float("nan")

print("\n" + "="*62)
print("SUMMARY (paste-ready)")
print("="*62)
print(f"ExpA final exponent p = {last_valid(histA['p_exp']):+.3f}   "
      f"(monopole -2 expected if transience alone is not a PG source)")
print(f"ExpB exponent p(t): first={next((p for p in histB['p_exp'] if np.isfinite(p)), float('nan')):+.3f}  "
      f"last={last_valid(histB['p_exp']):+.3f}")
print(f"ExpB vPG error in r=[10,50]: last={last_valid(histB['v_err_pg']):.2f}%")
print(f"ExpB |v(r=50)| trajectory: start->end "
      f"{abs(histB['v_at50'][1]) if len(histB['v_at50'])>1 else float('nan'):.3e} -> "
      f"{abs(histB['v_at50'][-1]):.3e}   (PG value {np.sqrt(2*GM/50.0):.3e})")
print(f"ExpB max drho/rho0 at end: {histB['max_drho'][-1]:+.3e}  "
      f"min: {histB['min_drho'][-1]:+.3e}")
print(f"ExpB front R(t): final {histB['R_front'][-1]:.0f} at t={histB['t'][-1]:.0f} "
      f"(causal c*t + r_min = {histB['t'][-1] + r_min:.0f})")
print("""
HOW TO READ:
 ExpA: p -> -2 means a causally-switched-on extraction just establishes
   the steady monopole behind the front. Transience alone is NOT a PG
   source. (Any other exponent: report it, that would be new.)
 ExpB, outcome (a) SUSTAINED FRONT: p(t) near -0.5 in the interior,
   |v(50,t)| approaching and HOLDING near the PG value while drho grows
   slowly -> the expanding-front configuration is dynamically coherent;
   the front trajectory R(t) ~ c t is the finite-age/finite-extent
   signature, and the quench time (extrapolate drho growth to ~U) sets
   its lifetime.
 ExpB, outcome (b) QUENCH: |v(50,t)| rises then decays toward 0 while
   drho/rho0 saturates near +U = GM/(c^2 r) -> the medium stalls into
   the HYDROSTATIC state, i.e. the static alpha=-1 configuration the
   framework itself proves pathological. The transient loophole then
   closes dynamically, and paper_nogo's scope remark should be updated
   to report this test.
 Either outcome is a real result. Do not fit conclusions to hopes.
""")
