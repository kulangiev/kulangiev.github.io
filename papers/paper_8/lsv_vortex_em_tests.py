"""
lsv_vortex_em_tests.py
=======================================================================
Test battery for the logarithmic superfluid vacuum (LSV) program:

SUITE A -- 2D emergent electrodynamics (particle-vortex duality)
  A1  Solver calibration: Bogoliubov dispersion w^2 = c^2 k^2 + k^4/4
      (the k^4 term is the NON-relativistic quantum-pressure term --
       its presence validates the solver; the relativistic log-KG of
       the papers has no such term, P1 v20)
  A2  "Magnetism" check: single-vortex velocity field v_theta = n/r
      (Biot-Savart form; vortex axis = flux line)
  A3  "2D Coulomb potential": vortex-antivortex pair energy E(d) ~ ln d
  A4  "2D Coulomb force/Magnus": dipole translation speed v(d) = 1/d
  A5  Like charges: same-sign pair co-rotation Omega(d) = 2/d^2
  A6  Larmor analog: radiative inspiral of a tight vortex dipole

SUITE B -- axisymmetric 3D: polar-jet hypothesis (continuity problem)
  B1  Vortex-line ground state (imaginary time), core ~ xi, v_theta=n/r
  B2  CONTROL: gravity-analog accretion with NO vortex (n=0):
      flux stays isotropic, density accumulates
  B3  EXPERIMENT: gravity-analog accretion WITH vortex line (n=1):
      does outflow collimate along the vortex axis (polar jets)?
      does density accumulation slow vs control?
  B4  Mass budget bookkeeping: inflow vs axial outflow vs accumulation

Units: hbar = m = b = rho0 = 1  =>  c_s = sqrt(b/m) = 1,
       healing length xi = hbar/sqrt(2 m b) = 1/sqrt(2) ~ 0.707.
Log-GPE:  i psi_t = -(1/2) Lap psi - b ln(|psi|^2/rho0) psi  (+ V_ext psi)

All figures saved to disk in the working directory.
Set TEST_MODE = True for a quick CPU shakedown (small grids).
=======================================================================
"""

import torch
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import time

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"Running on: {device}")
if device.type == 'cuda':
    print(f"GPU: {torch.cuda.get_device_name()}")

# ---------------------------------------------------------------
TEST_MODE = False          # True = tiny grids / short runs (shakedown)
RUN_A = True
RUN_B = True
# ---------------------------------------------------------------

XI = 1.0/np.sqrt(2.0)      # healing length in code units
CDTYPE = torch.complex64
RDTYPE = torch.float32

summary = []               # (test, measured, expected, verdict)

def report(name, measured, expected, ok):
    summary.append((name, measured, expected, "PASS" if ok else "CHECK"))
    print(f"  [{name}] measured: {measured}   expected: {expected}   "
          f"-> {'PASS' if ok else 'CHECK'}")

# =================================================================
#  SUITE A : 2D split-step log-GPE
# =================================================================
class GPE2D:
    def __init__(self, N, dx, dt):
        self.N, self.dx, self.dt = N, dx, dt
        x = (torch.arange(N, device=device, dtype=RDTYPE) - N//2) * dx
        self.X, self.Y = torch.meshgrid(x, x, indexing='ij')
        k = 2*np.pi*torch.fft.fftfreq(N, d=dx).to(device=device, dtype=RDTYPE)
        KX, KY = torch.meshgrid(k, k, indexing='ij')
        self.K2 = (KX**2 + KY**2)
        self.kin_half = torch.exp(-0.5j * self.K2 * (dt/2)).to(CDTYPE)
        self.kin_half_imag = torch.exp(-0.5 * self.K2 * (dt/2)).to(CDTYPE)

    def log_pot(self, psi):
        rho = (psi.real**2 + psi.imag**2).clamp(min=1e-12)
        # STABLE (defocusing) branch: V = +b ln(rho/rho0). The focusing
        # sign (-b ln rho) hosts Gaussons but its uniform background is
        # modulationally unstable; vortices-on-background tests require
        # the superfluid branch (cf. NR-SVT first sound c_s^2 = -Db/hbar
        # with the appropriate sign, and the relativistic background
        # stability of P1).
        return torch.log(rho)           # b=1, rho0=1

    def step(self, psi, Vext=None, imag=False):
        kh = self.kin_half_imag if imag else self.kin_half
        psi = torch.fft.ifft2(kh * torch.fft.fft2(psi))
        V = self.log_pot(psi)
        if Vext is not None:
            V = V + Vext
        phase = (-self.dt) * V if imag else (-1j*self.dt) * V.to(CDTYPE)
        psi = psi * torch.exp(phase)
        psi = torch.fft.ifft2(kh * torch.fft.fft2(psi))
        return psi

def imprint_vortices(g, vortices):
    """vortices: list of (x0, y0, n). Returns psi with cores + winding."""
    psi = torch.ones_like(g.X, dtype=CDTYPE)
    for (x0, y0, n) in vortices:
        r = torch.sqrt((g.X-x0)**2 + (g.Y-y0)**2)
        th = torch.atan2(g.Y-y0, g.X-x0)
        amp = torch.tanh(r/XI).to(CDTYPE)
        psi = psi * amp * torch.exp(1j*n*th.to(CDTYPE))
    return psi

def find_vortices(psi, dx, N):
    """Plaquette phase-winding detector. Returns (+list, -list) of (x,y)."""
    th = torch.angle(psi)
    def wrap(a): return torch.remainder(a + np.pi, 2*np.pi) - np.pi
    w = (wrap(th[1:, :-1]-th[:-1, :-1]) + wrap(th[1:, 1:]-th[1:, :-1])
         + wrap(th[:-1, 1:]-th[1:, 1:]) + wrap(th[:-1, :-1]-th[:-1, 1:]))
    pos = torch.nonzero(w >  3.0)
    neg = torch.nonzero(w < -3.0)
    def to_xy(idx):
        return [((i.item()+0.5-N//2)*dx, (j.item()+0.5-N//2)*dx)
                for i, j in idx]
    return to_xy(pos), to_xy(neg)

def cluster_centroid(pts):
    if len(pts) == 0:
        return None
    a = np.array(pts)
    return a.mean(axis=0)

def energy_2d(psi, g):
    """E = int 1/2|grad psi|^2 + U(rho),  U = -rho(ln rho - 1) (b=rho0=1)."""
    psik = torch.fft.fft2(psi)
    grad2 = torch.fft.ifft2(g.K2 * psik)
    kinetic = 0.5 * (psi.conj()*grad2).real
    rho = (psi.real**2 + psi.imag**2).clamp(min=1e-12)
    U = rho*(torch.log(rho) - 1.0)      # dU/drho = ln(rho), stable branch
    return ((kinetic + U).sum() * g.dx**2).item()

def suite_A():
    print("\n" + "="*65 + "\nSUITE A : 2D emergent electrodynamics\n" + "="*65)
    N  = 128 if TEST_MODE else 512
    dx = 0.35
    dt = 0.01
    g = GPE2D(N, dx, dt)
    L = N*dx

    # ---------------- A1 : dispersion ----------------
    print("\nA1: Bogoliubov dispersion of the log condensate")
    ks, ws = [], []
    n_modes = 3 if TEST_MODE else 6
    k_targets = np.linspace(0.5, 1.3, n_modes)
    for kt in k_targets:
        m = max(1, int(round(kt*L/(2*np.pi))))
        kx = 2*np.pi*m/L
        eps = 1e-3
        psi = (1.0 + eps*torch.cos(kx*g.X)).to(CDTYPE)
        amps, ts = [], []
        steps = 3000 if TEST_MODE else 6000   # t = 30 / 60: several periods
        for s in range(steps):
            psi = g.step(psi)
            if s % 2 == 0:
                a = ((psi.real-1.0)*torch.cos(kx*g.X)).mean().item()
                amps.append(a); ts.append((s+1)*dt)
        amps = np.array(amps); ts = np.array(ts)
        # frequency from FFT of the mode amplitude
        sig = amps - amps.mean()
        sp = np.abs(np.fft.rfft(sig, n=8*len(sig)))
        fr = np.fft.rfftfreq(8*len(sig), d=ts[1]-ts[0])
        i0 = np.argmax(sp[1:]) + 1
        # parabolic interpolation around the peak
        if 1 <= i0 < len(sp)-1:
            a, b, c = sp[i0-1], sp[i0], sp[i0+1]
            di = 0.5*(a - c)/(a - 2*b + c + 1e-30)
        else:
            di = 0.0
        w = 2*np.pi*(fr[i0] + di*(fr[1]-fr[0]))
        ks.append(kx); ws.append(w)
    ks = np.array(ks); ws = np.array(ws)
    # fit w^2 = c^2 k^2 + q k^4
    A = np.vstack([ks**2, ks**4]).T
    coef, *_ = np.linalg.lstsq(A, ws**2, rcond=None)
    c2_fit, q_fit = coef
    plt.figure(figsize=(6, 4.5))
    kk = np.linspace(ks.min()*0.8, ks.max()*1.1, 200)
    plt.plot(ks, ws**2, 'o', label='measured $\\omega^2$')
    plt.plot(kk, c2_fit*kk**2 + q_fit*kk**4, '-',
             label=f'fit: $c^2$={c2_fit:.3f}, $k^4$ coef={q_fit:.3f}')
    plt.plot(kk, kk**2 + kk**4/4, '--', label='theory: $k^2 + k^4/4$')
    plt.xlabel('$k$'); plt.ylabel('$\\omega^2$'); plt.legend()
    plt.title('A1: log-GPE Bogoliubov dispersion')
    plt.tight_layout(); plt.savefig('fig_A1_dispersion.png', dpi=150)
    plt.close()
    report("A1 c_s^2", f"{c2_fit:.3f}", "1.000",
           abs(c2_fit-1.0) < 0.1)
    report("A1 k^4 coef", f"{q_fit:.3f}", "0.250 (NR quantum pressure)",
           abs(q_fit-0.25) < 0.12)

    # ---------------- A2 : v_theta = n/r (magnetism/Biot-Savart) ------
    print("\nA2: single-vortex velocity field (Biot-Savart form)")
    D = L*0.5
    psi = imprint_vortices(g, [(-D/2, 0.0, +1), (D/2, 0.0, -1)])
    for _ in range(60):                      # brief imaginary-time clean-up
        psi = g.step(psi, imag=True)
    # measure v_theta around the + vortex at (-D/2,0)
    rho = (psi.real**2 + psi.imag**2)
    # current J = Im(psi* grad psi)
    def current(psi):
        dpx = (torch.roll(psi, -1, 0) - torch.roll(psi, 1, 0))/(2*dx)
        dpy = (torch.roll(psi, -1, 1) - torch.roll(psi, 1, 1))/(2*dx)
        Jx = (psi.conj()*dpx).imag
        Jy = (psi.conj()*dpy).imag
        return Jx, Jy
    Jx, Jy = current(psi)
    vx, vy = Jx/rho.clamp(min=1e-9), Jy/rho.clamp(min=1e-9)
    rr = torch.sqrt((g.X+D/2)**2 + g.Y**2)
    tx, ty = -g.Y/rr.clamp(min=1e-9), (g.X+D/2)/rr.clamp(min=1e-9)
    vth = vx*tx + vy*ty
    rbins = np.linspace(2*XI, D/3, 14)
    vprof, rmid = [], []
    for i in range(len(rbins)-1):
        m = (rr > rbins[i]) & (rr <= rbins[i+1])
        if m.sum() > 0:
            vprof.append(vth[m].mean().item())
            rmid.append(0.5*(rbins[i]+rbins[i+1]))
    rmid = np.array(rmid); vprof = np.array(vprof)
    sl, b0 = np.polyfit(np.log(rmid), np.log(np.abs(vprof)), 1)
    plt.figure(figsize=(6, 4.5))
    plt.loglog(rmid, np.abs(vprof), 'o', label='measured $v_\\theta$')
    plt.loglog(rmid, np.exp(b0)*rmid**sl, '-',
               label=f'fit slope {sl:.3f}')
    plt.loglog(rmid, 1.0/rmid, '--', label='theory $1/r$')
    plt.xlabel('$r$'); plt.ylabel('$v_\\theta$'); plt.legend()
    plt.title('A2: vortex velocity field (Biot-Savart analog)')
    plt.tight_layout(); plt.savefig('fig_A2_biot_savart.png', dpi=150)
    plt.close()
    report("A2 v_theta slope", f"{sl:.3f}", "-1.000 (B of a wire)",
           abs(sl+1.0) < 0.1)

    # ---------------- A3 : pair energy E(d) ~ ln d (2D Coulomb) ------
    print("\nA3: vortex pair energy vs separation (2D Coulomb potential)")
    dvals = [10, 14, 19, 25, 32] if not TEST_MODE else [5, 7]
    dvals = [d for d in dvals if d < L/6]
    Es = []
    E_unif = energy_2d(torch.ones_like(g.X, dtype=CDTYPE), g)
    for d in dvals:
        psi = imprint_vortices(g, [(-d/2, 0.0, +1), (d/2, 0.0, -1)])
        for _ in range(200):
            psi = g.step(psi, imag=True)
        Es.append(energy_2d(psi, g) - E_unif)
    Es = np.array(Es, dtype=float); dlog = np.log(np.array(dvals, float))
    slE, b0E = np.polyfit(dlog, Es, 1)
    # theory: E = (pi*rho0*kappa^2/ (2pi)^2)*... = 2*pi*rho0*(hbar n/m)^2 *
    #         ln(d/a) => coefficient 2*pi in code units
    plt.figure(figsize=(6, 4.5))
    plt.plot(dlog, Es, 'o', label='measured $\\Delta E$')
    plt.plot(dlog, slE*dlog + b0E, '-',
             label=f'fit: slope {slE:.2f}')
    plt.xlabel('$\\ln d$'); plt.ylabel('$E_{pair}$')
    plt.legend(); plt.title('A3: pair energy $\\propto \\ln d$ (2D Coulomb)')
    plt.tight_layout(); plt.savefig('fig_A3_pair_energy.png', dpi=150)
    plt.close()
    if len(dvals) >= 3:
        r2 = np.corrcoef(dlog, Es)[0, 1]**2
        report("A3 E(d) ~ ln d, R^2", f"{r2:.4f}, slope={slE:.2f}",
               "R^2 ~ 1, slope ~ 2*pi=6.28", r2 > 0.98 and slE > 0)
    else:
        report("A3 E(d) slope (2 pts)", f"{slE:.2f}",
               "~ 2*pi=6.28 (>0)", slE > 0)

    # ---------------- A4 : dipole speed v = 1/d ----------------------
    print("\nA4: vortex-dipole translation speed (Coulomb/Magnus)")
    dvals4 = [6, 9, 13, 19] if not TEST_MODE else [6, 12]
    vmeas = []
    for d in dvals4:
        psi = imprint_vortices(g, [(0.0, +d/2, +1), (0.0, -d/2, -1)])
        for _ in range(40):
            psi = g.step(psi, imag=True)
        # dipole speed ~ 1/d; run until travel ~ 3 units
        steps = int(3*d/dt)
        steps = min(steps, 2500 if TEST_MODE else 8000)
        p0 = None; p1 = None
        for s in range(steps):
            psi = g.step(psi)
            if s == 0 or s == steps-1:
                pos, _neg = find_vortices(psi, dx, N)
                c = cluster_centroid(pos)
                if s == 0: p0 = c
                else: p1 = c
        if p0 is None or p1 is None:
            vmeas.append(np.nan); continue
        vmeas.append((p1[0]-p0[0]) / ((steps-1)*dt))
    vmeas = np.array(vmeas, float)
    dv = np.array(dvals4, float)
    msk = np.isfinite(vmeas) & (vmeas > 0)
    if msk.sum() < 2:
        report("A4 v(d) slope", "insufficient data", "-1.000", False)
        sl4, b4 = np.nan, np.nan
    else:
        sl4, b4 = np.polyfit(np.log(dv[msk]), np.log(vmeas[msk]), 1)
    plt.figure(figsize=(6, 4.5))
    if msk.sum() >= 2:
        plt.loglog(dv[msk], vmeas[msk], 'o', label='measured $v(d)$')
        plt.loglog(dv, np.exp(b4)*dv**sl4, '-', label=f'fit slope {sl4:.3f}')
    plt.loglog(dv, 1.0/dv, '--', label='theory $v=1/d$')
    plt.xlabel('$d$'); plt.ylabel('dipole speed'); plt.legend()
    plt.title('A4: dipole translation (2D Coulomb force via Magnus)')
    plt.tight_layout(); plt.savefig('fig_A4_dipole_speed.png', dpi=150)
    plt.close()
    if np.isfinite(sl4):
        report("A4 v(d) slope", f"{sl4:.3f}", "-1.000",
               abs(sl4+1.0) < 0.15)

    # ---------------- A5 : same-sign co-rotation Omega = 2/d^2 -------
    print("\nA5: same-sign pair co-rotation (like charges)")
    dvals5 = [8, 12, 17] if not TEST_MODE else [8, 14]
    Om = []
    for d in dvals5:
        # neutralize total winding with a far antipair near box corners
        far = L*0.42
        psi = imprint_vortices(g, [(-d/2, 0, +1), (d/2, 0, +1),
                                   (-far, far, -1), (far, far, -1)])
        for _ in range(40):
            psi = g.step(psi, imag=True)
        steps = int(0.3*d**2/dt) if TEST_MODE else int((np.pi*d**2/4)/dt)
        steps = min(steps, 2500 if TEST_MODE else 25000)
        angs, ts = [], []
        for s in range(steps):
            psi = g.step(psi)
            if s % 10 == 0:
                pos, _ = find_vortices(psi, dx, N)
                # keep only positives within the central window (exclude
                # the far neutralizing pair near the box corners)
                Rwin = 1.5*d
                pos = [p for p in pos if p[0]**2+p[1]**2 < Rwin**2]
                pts = sorted(pos, key=lambda p: p[0]**2+p[1]**2)[:2]
                if len(pts) == 2:
                    vec = np.array(pts[0]) - np.array(pts[1])
                    angs.append(np.arctan2(vec[1], vec[0]) % np.pi)
                    ts.append(s*dt)
        angs = np.unwrap(np.array(angs), period=np.pi); ts = np.array(ts)
        if len(ts) > 3:
            Om.append(abs(np.polyfit(ts, angs, 1)[0]))
        else:
            Om.append(np.nan)
    Om = np.array(Om, float); dv5 = np.array(dvals5, float)
    msk = np.isfinite(Om) & (Om > 0)
    if msk.sum() < 2:
        report("A5 Omega(d) slope", "insufficient data", "-2.000", False)
        sl5, b5 = np.nan, np.nan
    else:
        sl5, b5 = np.polyfit(np.log(dv5[msk]), np.log(Om[msk]), 1)
    plt.figure(figsize=(6, 4.5))
    if msk.sum() >= 2:
        plt.loglog(dv5[msk], Om[msk], 'o', label='measured $\\Omega(d)$')
        plt.loglog(dv5, np.exp(b5)*dv5**sl5, '-', label=f'fit slope {sl5:.3f}')
    plt.loglog(dv5, 2.0/dv5**2, '--', label='theory $\\Omega = 2/d^2$')
    plt.xlabel('$d$'); plt.ylabel('$\\Omega$'); plt.legend()
    plt.title('A5: same-sign pair co-rotation')
    plt.tight_layout(); plt.savefig('fig_A5_corotation.png', dpi=150)
    plt.close()
    if np.isfinite(sl5):
        report("A5 Omega(d) slope", f"{sl5:.3f}", "-2.000",
               abs(sl5+2.0) < 0.25)

    # ---------------- A6 : radiative inspiral (Larmor analog) --------
    print("\nA6: radiative inspiral of a tight dipole (Larmor analog)")
    d0 = 5.0
    psi = imprint_vortices(g, [(0.0, +d0/2, +1), (0.0, -d0/2, -1)])
    for _ in range(40):
        psi = g.step(psi, imag=True)
    steps = 600 if TEST_MODE else 20000
    seps, ts = [], []
    annihilated = False
    for s in range(steps):
        psi = g.step(psi)
        if s % 25 == 0:
            pos, neg = find_vortices(psi, dx, N)
            cp, cn = cluster_centroid(pos), cluster_centroid(neg)
            if cp is None or cn is None:
                annihilated = True; break          # pair gone = full inspiral
            seps.append(float(np.hypot(*(np.array(cp)-np.array(cn)))))
            ts.append(s*dt)
    seps = np.array(seps); ts = np.array(ts)
    plt.figure(figsize=(6, 4.5))
    plt.plot(ts, seps, '-')
    plt.xlabel('$t$'); plt.ylabel('pair separation $d(t)$')
    plt.title('A6: dipole inspiral by sound emission (Larmor analog)')
    plt.tight_layout(); plt.savefig('fig_A6_inspiral.png', dpi=150)
    plt.close()
    shrink = (seps[0] - seps[-1])/max(seps[0], 1e-9) if len(seps) > 1 else 0.0
    ok6 = annihilated or shrink > 0.02
    report("A6 net shrink", f"{100*shrink:.1f}%"
           + (" + annihilated" if annihilated else ""),
           "> 0 or annihilation", ok6)

# =================================================================
#  SUITE B : axisymmetric (r,z) log-GPE with winding n
# =================================================================
class GPEAxi:
    """psi(r,z) for Psi = psi(r,z) e^{i n theta}; FD + RK4."""
    def __init__(self, Nr, Nz, dr, dz, n, dt):
        self.Nr, self.Nz, self.dr, self.dz, self.n, self.dt = \
            Nr, Nz, dr, dz, n, dt
        r = (torch.arange(Nr, device=device, dtype=RDTYPE) + 0.5) * dr
        z = (torch.arange(Nz, device=device, dtype=RDTYPE) - Nz//2) * dz
        self.R, self.Z = torch.meshgrid(r, z, indexing='ij')
        self.cent = (n**2) / (2*self.R**2)
        # sponge toward reference near outer r and |z| edges
        wr = torch.clamp((self.R - (r[-1]-8.0))/8.0, 0, 1)
        wz = torch.clamp((self.Z.abs() - (z[-1]-8.0))/8.0, 0, 1)
        self.sponge = 2.0*(wr**2 + wz**2)

    def lap(self, f):
        dr, dz = self.dr, self.dz
        frp = torch.cat([f[1:], f[-1:]], 0)
        frm = torch.cat([f[:1]*(1 if self.n == 0 else -1), f[:-1]], 0)
        # r=0 ghost: psi(-r) = psi(r) for n=0 (even), -psi(r) for n>=1 (odd)
        fzp = torch.cat([f[:, 1:], f[:, -1:]], 1)
        fzm = torch.cat([f[:, :1], f[:, :-1]], 1)
        d2r = (frp - 2*f + frm)/dr**2
        d1r = (frp - frm)/(2*dr)
        d2z = (fzp - 2*f + fzm)/dz**2
        return d2r + d1r/self.R + d2z

    def H(self, psi, Vext=None):
        rho = (psi.real**2 + psi.imag**2).clamp(min=1e-12)
        V = torch.log(rho) + self.cent   # stable (defocusing) branch
        if Vext is not None:
            V = V + Vext
        return -0.5*self.lap(psi) + V.to(CDTYPE)*psi

    def rk4(self, psi, Vext=None, imag=False, psi_ref=None):
        dt = self.dt
        fac = -1.0 if imag else -1j

        def rhs(p):
            out = fac*self.H(p, Vext)
            if psi_ref is not None:
                out = out - self.sponge.to(CDTYPE)*(p - psi_ref)
            return out
        k1 = rhs(psi)
        k2 = rhs(psi + 0.5*dt*k1)
        k3 = rhs(psi + 0.5*dt*k2)
        k4 = rhs(psi + dt*k3)
        return psi + (dt/6)*(k1 + 2*k2 + 2*k3 + k4)

def shell_flux(gx, psi, Rs, dRs=1.5, nbins=9):
    """Radial (spherical) mass flux binned in |cos theta| on shell s=Rs."""
    dr, dz = gx.dr, gx.dz
    dpr = (torch.cat([psi[1:], psi[-1:]], 0)
           - torch.cat([psi[:1], psi[:-1]], 0))/(2*dr)
    dpz = (torch.cat([psi[:, 1:], psi[:, -1:]], 1)
           - torch.cat([psi[:, :1], psi[:, :-1]], 1))/(2*dz)
    Jr = (psi.conj()*dpr).imag
    Jz = (psi.conj()*dpz).imag
    s = torch.sqrt(gx.R**2 + gx.Z**2)
    Jrad = (gx.R*Jr + gx.Z*Jz)/s.clamp(min=1e-9)
    mask = (s - Rs).abs() < dRs/2
    mu = (gx.Z/s.clamp(min=1e-9)).abs()       # |cos theta|
    area_w = 2*np.pi*gx.R*dr*dz/dRs           # cell -> shell area weight
    edges = np.linspace(0, 1, nbins+1)
    flux = np.zeros(nbins)
    for i in range(nbins):
        m = mask & (mu >= edges[i]) & (mu < edges[i+1])
        if m.sum() > 0:
            flux[i] = (Jrad[m]*area_w[m]).sum().item()
    return edges, flux

def suite_B():
    print("\n" + "="*65 + "\nSUITE B : axisymmetric polar-jet experiment\n"
          + "="*65)
    if TEST_MODE:
        Nr, Nz, steps_rt = 96, 160, 300
    else:
        Nr, Nz, steps_rt = 384, 768, 30000
    dr = dz = 0.35
    dt = 0.02
    Rmax, Zmax = Nr*dr, (Nz//2)*dz
    Rs_probe = min(0.55*Rmax, 0.45*Zmax)
    Ag = 0.06                     # gravity-analog strength (subsonic)
    soft = 2.0
    Gam, w_abs = 0.08, 3.0        # central absorber (gravity sink analog)

    results = {}
    for n_wind, tag in [(1, "vortex n=1"), (0, "control n=0")]:
        print(f"\nB: preparing ground state ({tag}) ...")
        gx = GPEAxi(Nr, Nz, dr, dz, n_wind, dt)
        psi = torch.tanh(gx.R/XI).to(CDTYPE) if n_wind >= 1 \
            else torch.ones_like(gx.R, dtype=CDTYPE)
        it_steps = 150 if TEST_MODE else 3000
        for s in range(it_steps):
            psi = gx.rk4(psi, imag=True)
        psi_ref = psi.clone()

        if n_wind == 1:
            # ---- B1 checks ----
            rho = (psi.real**2 + psi.imag**2)
            mid = Nz//2
            prof = rho[:, mid].cpu().numpy()
            rax = ((np.arange(Nr)+0.5)*dr)
            core = rax[np.argmax(prof > 0.5)]
            plt.figure(figsize=(6, 4.5))
            plt.plot(rax[:80], prof[:80], '-')
            plt.axvline(XI, ls='--', label='$\\xi$')
            plt.xlabel('$r$'); plt.ylabel('$\\rho/\\rho_0$'); plt.legend()
            plt.title('B1: vortex-line core profile')
            plt.tight_layout(); plt.savefig('fig_B1_core.png', dpi=150)
            plt.close()
            report("B1 core half-density radius", f"{core:.2f}",
                   f"~xi={XI:.2f} (O(1) x xi)", 0.3*XI < core < 3*XI)

        # ---- gravity-analog real-time run ----
        print(f"B: real-time accretion run ({tag}) ...")
        s2 = gx.R**2 + gx.Z**2
        Vg = (-Ag/torch.sqrt(s2 + soft**2)).to(CDTYPE) \
            - 1j*Gam*torch.exp(-s2/(2*w_abs**2)).to(CDTYPE)
        ts, drho_core, colls = [], [], []
        t0 = time.time()
        for s in range(steps_rt):
            psi = gx.rk4(psi, Vext=Vg, psi_ref=psi_ref)
            if torch.isnan(psi.real).any():
                print(f"  NaN at step {s}"); break
            if s % max(1, steps_rt//30) == 0:
                rho = (psi.real**2 + psi.imag**2)
                m_in = (torch.sqrt(s2) < 0.5*Rs_probe)
                drho_core.append((rho[m_in].mean()-1.0).item())
                edges, flux = shell_flux(gx, psi, Rs_probe)
                pol = flux[edges[:-1] >= 0.8].sum()
                eq = flux[edges[:-1] < 0.3].sum()
                colls.append((pol, eq))
                ts.append(s*dt)
                if s % max(1, steps_rt//6) == 0:
                    print(f"  step {s:>6d} t={s*dt:7.1f} "
                          f"d_rho_core={drho_core[-1]:+.4f} "
                          f"pole_flux={pol:+.3e} eq_flux={eq:+.3e} "
                          f"wall={time.time()-t0:.0f}s")
        results[n_wind] = dict(ts=np.array(ts),
                               drho=np.array(drho_core),
                               coll=np.array(colls),
                               edges=edges, flux_last=flux,
                               psi=psi, gx=gx)

    # ---- B2/B3 comparison figures ----
    plt.figure(figsize=(6, 4.5))
    for n_wind, lab, col in [(0, 'control n=0', '#D55E00'),
                             (1, 'vortex n=1', '#0072B2')]:
        r = results[n_wind]
        plt.plot(r['ts'], r['drho'], '-', color=col, label=lab)
    plt.xlabel('$t$'); plt.ylabel('$\\langle\\delta\\rho/\\rho_0\\rangle$ (core region)')
    plt.legend(); plt.title('B3: density accumulation, vortex vs control')
    plt.tight_layout(); plt.savefig('fig_B3_accumulation.png', dpi=150)
    plt.close()

    plt.figure(figsize=(6, 4.5))
    for n_wind, lab, col in [(0, 'control n=0', '#D55E00'),
                             (1, 'vortex n=1', '#0072B2')]:
        r = results[n_wind]
        e = r['edges']
        mids = 0.5*(e[:-1]+e[1:])
        plt.plot(mids, r['flux_last'], 'o-', color=col, label=lab)
    plt.axhline(0, color='gray', lw=0.5)
    plt.xlabel('$|\\cos\\theta|$  (1 = pole, 0 = equator)')
    plt.ylabel('shell mass flux (out > 0)')
    plt.legend(); plt.title('B3: angular flux distribution at $t_{end}$')
    plt.tight_layout(); plt.savefig('fig_B3_angular_flux.png', dpi=150)
    plt.close()

    # flow map for the vortex run
    r1 = results[1]; gx = r1['gx']; psi = r1['psi']
    rho = (psi.real**2+psi.imag**2).cpu().numpy()
    plt.figure(figsize=(7, 5))
    plt.imshow(rho.T, origin='lower', aspect='auto',
               extent=[0, gx.Nr*gx.dr, -gx.Nz//2*gx.dz, gx.Nz//2*gx.dz],
               vmin=0.9, vmax=1.1, cmap='RdBu_r')
    plt.colorbar(label='$\\rho/\\rho_0$')
    plt.xlabel('$r$'); plt.ylabel('$z$')
    plt.title('B3: final density (vortex axis = z)')
    plt.tight_layout(); plt.savefig('fig_B3_density_map.png', dpi=150)
    plt.close()

    # ---- verdicts + B4 budget ----
    c1 = results[1]['coll'][-1]; c0 = results[0]['coll'][-1]
    pole_net_vortex, eq_net_vortex = c1
    pole_net_ctrl, eq_net_ctrl = c0
    jet = (pole_net_vortex > 0) and \
          (pole_net_vortex > 3*max(pole_net_ctrl, 1e-12))
    report("B3 polar outflow (vortex)", f"{pole_net_vortex:+.3e}",
           "> 0 and >> control if jets form", jet)
    slow = results[1]['drho'][-1] < 0.7*results[0]['drho'][-1]
    report("B3 accumulation slowed vs control",
           f"{results[1]['drho'][-1]:+.4f} vs {results[0]['drho'][-1]:+.4f}",
           "vortex < control if redirection works", slow)
    tot_in = -results[1]['flux_last'][results[1]['flux_last'] < 0].sum()
    tot_out = results[1]['flux_last'][results[1]['flux_last'] > 0].sum()
    print(f"\nB4 mass budget on probe shell (vortex run): "
          f"inflow={tot_in:.3e}  outflow={tot_out:.3e}  "
          f"net={tot_out-tot_in:+.3e}")

# =================================================================
t_start = time.time()
if RUN_A:
    suite_A()
if RUN_B:
    suite_B()

print("\n" + "="*65 + "\nSUMMARY\n" + "="*65)
for name, meas, exp, verdict in summary:
    print(f"  {verdict:5s}  {name:32s} measured {meas}  | expected {exp}")
print(f"\nTotal wall time: {time.time()-t_start:.0f}s")
print("Figures saved: fig_A1..A6, fig_B1, fig_B3_* in working directory.")
