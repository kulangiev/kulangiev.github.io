# D1 — escapes (A) and (C) CLOSED: the turbulence family

**Status:** both closed, August 2026. The r^{-3/2} sink halo required by the PG
profile does not arise from quantum-turbulent dissipation, whether the tangle is
sought spontaneously (A) or imposed (C).

Scripts: `pg_sink_profile.py`, `pg_tangle_profile_v2.py`.

---

## The hypothesis being tested

The gravity sector needs the Painleve-Gullstrand inflow `v ∝ r^{-1/2}`, which is
assumed in P1 and derived nowhere. Route 1 (static Poisson + Bernoulli) is
forbidden by paper_4_nogo; Route 2 (steady sink continuity, localised source)
gives Bondi `v ∝ r^{-2}`.

The turbulence lead came from asking what *distributed* sink law selects PG. For
a power law `v ∝ r^{-p}`, requiring `∇·v ∝ v^n` forces

    p = 1/(n-1)

so `n = 3/2 → p = 2` (Bondi), `n = 2 → p = 1`, and **`n = 3 → p = 1/2` (PG)**.
Exactly: for PG, `∇·v = 3v^3/(4GM)`, with constant coefficient. A sink rate
proportional to the **cube** of the local flow velocity uniquely selects the PG
profile — and `ε ~ v^3/ℓ` is the Kolmogorov dissipation scaling, realised in
superfluids as Vinen quantum-turbulence dissipation through a vortex tangle.

Hence: **does a vortex tangle around a sink supply the v^3 dissipation and
produce PG?** Escape (A) = tangle arises spontaneously. Escape (C) = tangle is
sustained by two-fluid counterflow.

---

## Escape (A) — spontaneous turbulence: CLOSED

**Test.** 3D GPE, absorbing core (the sink), fixed-density outer reservoir,
no dissipation law imposed. Measure the emergent radial profile.

Important: the first attempt used the framework's own focusing potential
`V = -b ρ ln(ρ/ρ_c)`, for which `c_s² = ρ dμ/dρ = -b < 0`. The uniform
background is modulationally unstable, no steady flow exists, and the run
produced only wandering exponents at `R² ~ 0.1-0.5`. That run is void. The
stable branch `μ = +b ln(ρ/ρ_c)`, `c_s² = +b > 0`, was used instead — a generic
stable superfluid, not the framework's medium, which is the correct proxy for
the hydrodynamic question being asked.

**Result.** `p = 2.000 ± 0.01`, `R² > 0.9`, stable over more than two
sound-crossing times (60+ consecutive measurements from t ≈ 300 to t ≈ 490).
Mass flux `Φ(r)` constant in r: no distributed sink. **Laminar Bondi**,
reproducing the analytic Route-2 result from microphysics with nothing imposed.

**Why no turbulence appeared, and why it cannot.**

- *Topological.* Superfluid velocity is potential flow, `v = ∇S/m`, so
  `curl v ≡ 0` except at phase singularities. A spherically symmetric radial
  inflow has no symmetry-breaking source — no obstacle, no rotation, no
  counterflow — so nothing nucleates a vortex at **any** flow speed. Raising the
  sink rate makes the inflow faster, not turbulent. (Transonic *is* reachable
  numerically: Mach 1 at the measurement edge needs only `gamma_s ≈ 2.4`, versus
  the `0.5` used, which gave Mach ≈ 0.21. Speed was never the obstacle.)
- *Physical regime.* Where PG is actually claimed to hold, the inflow is
  overwhelmingly subsonic: `v_PG/c ≈ 3.7e-5` at Earth's surface, `2.1e-3` at the
  Sun's, `1e-1` even at 100 Schwarzschild radii from Sgr A*. The turbulent
  regime is not where the profile has to be explained.

---

## Escape (C) — counterflow-sustained turbulence: CLOSED

Escape (C) splits into two claims: **(1)** does a tangle produce PG at all, and
**(2)** can counterflow sustain one. Claim (1) is decisive and cheap — impose a
tangle and look — so it was tested first.

**Test.** Same stable-superfluid GPE with the sink, initialised with a dense
random vortex tangle (bandlimited random phase → genuine 3D phase
singularities). Profiles time-averaged from t = 180 onward, fit range restricted
to `r ≲ 12` where the sink signal exceeds the tangle's own circulation noise.

**Result: the tangle decays and the flow goes to Bondi as it does.**

| | t ≈ 220 (tangle alive) | t ≈ 590 (tangle gone) |
|---|---|---|
| vortex proxy | 0.151 | 0.008 |
| p | 0.91 (R² = 0.09) | 1.60 (R² = 0.85) |
| q | 0.07 (R² = 0.00) | 0.23 (R² = 0.41) |
| flux scatter | 0.55 | 0.145 |

The vortex proxy falls 0.175 → 0.008 (95% decay) monotonically from the first
measurement: **an imposed tangle does not self-sustain around a sink.** As the
vorticity leaves, `p` rises toward 2, the fit quality rises, and the flux
scatter falls toward constant-flux — the flow relaxes to Bondi. During the
tangle-alive phase the profile was never a power law at all (`R² < 0.4`), so it
never approached PG.

**Diagnostic caveat, recorded so it is not repeated.** The incompressible-energy
fraction `E_inc` used as a tangle-survival metric is **invalid in this geometry**:
it rose 0.74 → 0.89 while the vortex proxy collapsed. The cause is the cubic
periodic box with a spherical reservoir shell — the unforced corner regions
(`r` out to ≈ 55 versus `R_res` ≈ 26.9) generate spurious divergence-free flow
that dominates the Helmholtz decomposition. `E_inc` measured boundary artifacts,
not vortices. The density-hole vortex proxy is the reliable metric here. An
early reading of `E_inc` wrongly suggested the tangle was surviving.

**Also recorded:** the cumulative averaging window (t ≥ 180) straddled both the
tangle-alive and tangle-dead regimes, so the reported average `p ≈ 1.6` is a
blend of two states, not a physical exponent. Any future run must gate the
averaging on a stationarity criterion, not a fixed time.

**Claim (2) is therefore a genuine requirement, not a formality** — and forcing a
tangle continuously would mean imposing the vorticity by hand, in a regime real
gravitational inflow never reaches. That is not a derivation.

---

## Conclusion

The turbulence family is closed on three independent grounds:

1. Superfluid flow is potential; spherical symmetry provides no nucleation
   mechanism, at any Mach number.
2. Imposed vorticity decays without forcing, and the flow returns to Bondi as
   it does.
3. Gravitational inflow is subsonic by three to five orders of magnitude, so
   the turbulent regime is irrelevant to the regime where PG must hold.

The v^3 → PG algebra remains correct and is worth keeping: **any** mechanism
supplying a sink rate `∝ v^3` yields the PG profile. What is now excluded is
that quantum turbulence is that mechanism.

**D1 remains open on:**

- **(B) non-steady continuity** — drop the steady-state assumption; a genuinely
  time-dependent inflow may carry a different power law. Untested.
- **(D) background-set profile** — the PG profile may be fixed by the
  cosmological expansion / dark-energy background rather than by the local
  source. Favoured direction: every *local* route (static Poisson, steady
  continuity, spontaneous turbulence, imposed turbulence) has now failed, and
  the uniformity of that failure is itself evidence that the profile is not
  locally sourced.
