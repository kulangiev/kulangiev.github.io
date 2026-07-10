# Logarithmic Superfluid Vacuum — Research Program Roadmap

**Author:** B. B. Kulangiev
**Status:** Active multi-paper research program
**Methodology:** Bohmian/deterministic foundations of physics; emergent gravity, electromagnetism, and inertia from a relativistic logarithmic order parameter

---

## Program statement

The vacuum is a deterministic relativistic superfluid described by a complex order parameter ψ(x,t) obeying a logarithmic Klein-Gordon equation. Spacetime, gravity, electromagnetism, mass, charge, and time emerge as hydrodynamic consequences of this substrate. The methodological commitments are:

1. **Classical-field ontology.** ψ is a real physical field, not a quantum-mechanical wavefunction. |ψ|² is a number density, not a probability density.
2. **Deterministic substrate.** Quantum probabilities are epistemic; the underlying dynamics is deterministic Madelung-Bohm hydrodynamics.
3. **Preferred rest frame.** The condensate defines a physical preferred frame, identified with the cosmic vacuum frame (CMB rest frame). Lorentz invariance is emergent for fluctuations.
4. **Effective-theory status.** The framework is treated as classical effective field theory; the underlying UV-complete quantum theory is unspecified.
5. **Bohmian heritage.** The work draws on Madelung (1927), de Broglie (1927), Bohm (1952), and Holland (1993). It is *not* an extension of Zloshchastiev's Superfluid Vacuum Theory program, which derives gravity from non-relativistic quantum mechanics.

The program is open-ended. No paper is expected to be the "last word"; each contributes a piece of the picture.

---

## Master paper list

| ID | Title (abbreviated) | Status |
|---|---|---|
| P0 | An empirical constraint on H₀ from Ωγ = α² | Deposited (Zenodo + Qeios) |
| P1 | γ=1 light bending from log-KG | Deposited (Zenodo + Qeios); Qeios reviews received |
| P2 | Emergent G from collective PG | Deposited (Zenodo + Qeios); two Qeios peer reviews received; revised |
| P3 | Cosmology (w=−1, Hubble tension, T_CMB prediction) | Deposited (Zenodo) |
| P4 | Dark matter from frozen vacuum (no-go + frozen primordial templates + SPARC inverse problem) | Polishing; unresolved issues (not yet deposited) |
| P5 | Singularity regularization and the emergent Planck scale | Deposited (Zenodo + Qeios) |
| P6 | Emergent time | Drafted; held |
| P7 | Continuity / axial-outflow mechanism | Reframing — primary candidate tested numerically and not supported (see entry) |
| P8 | Maxwell from gauged log-KG | Deposited (Zenodo); major restructure complete |
| P9 | Variable c from EOS | Drafted; held; observationally high-risk |
| P10 | Gravitational invariance of Z₀ | Drafted; pivoting; may merge with P8 |
| P11 | Quantum Hall from log-condensate | Drafted; held; low priority |
| P-EMsim | Emergent 2+1D electrodynamics (simulation) | Result obtained; standalone paper planned (companion to P8) |
| P-inertia | m = E_v/c² from added mass | Drafted; held |
| P-foundations | Bohmian framework manifesto | Future |
| P-β | β=1 PPN derivation | Drafted (private) |
| P-PPN-2PN | Preferred-frame and conservation-law PPN parameters at 2PN | Concept; motivated by a Qeios review of P1 |
| P-WEP | Composition-dependent matter-condensate coupling and EP bounds | Concept; motivated by a Qeios review of P1 |
| P-strong | Strong-field gravity beyond the conformally-flat limit | Concept; program's principal structural gap |

**Public and under open review:** P0, P1, P2, P3, P5, P8. **Polishing (not yet public):** P4. **Held / future:** P6, P7, P9, P10, P11, P-EMsim, P-inertia, P-β, P-foundations, P-PPN-2PN, P-WEP, P-strong.

---

## Public release and review venue

The program is released on **Zenodo** (versioned DOIs) and **Qeios** (open post-publication peer review). The personal website **kulangiev.github.io** is the canonical entry point: every public paper has a stable redirect (#paper0, #paper1, …) pointing to its current DOI, so cross-references between papers survive new deposits through a single web-page edit.

A cold-submission attempt to *Foundations of Physics* for the core and cosmology papers resulted in editorial (desk) rejections without referee review — an expected outcome for an unaffiliated author submitting a multi-paper program, and not a verdict on the physics. The working decision is therefore: **Zenodo for archival + DOIs, Qeios for genuine, citable, public peer review.** Qeios is already delivering substantive reviews (P1 and P2), which is the validation channel the program actually needs.

**Currently visible on kulangiev.github.io:** P0, P1, P2, P3, P5, P8. **Held off the website until polished:** P4 and all held/future papers.

The discipline: a paper goes public only when it is dimensionally consistent, internally coherent with the rest of the public program, and free of overclaims.

---

## Status definitions

Each paper carries one of:

- **DRAFTED** — TeX exists, derivations sketched, may have errors
- **DIMENSIONALLY CONSISTENT** — all equations have correct units; major bugs cleared
- **INTERNALLY COHERENT** — no contradictions with other papers; cross-references resolve
- **REVIEWABLE** — quality sufficient for an external referee; no obvious overclaims
- **DEPOSITED** — public on Zenodo (and, where applicable, under open review on Qeios)
- **REVIEWED** — has received external peer review (e.g. via Qeios)
- **PUBLISHED** — peer-reviewed and accepted by an indexed journal

Advancement is irreversible: a paper does not regress a tier even if rejected. The previous tier is the gateway for the next round of work.

---

## Per-paper tracking

### P0 — Empirical constraint on H₀ from Ωγ = α²

**Status:** Deposited (Zenodo + Qeios).
**Content:** The relation Ωγ = α² is timestamped as a falsifiable empirical observation; combined with FIRAS it yields H₀ ≈ 68.15 km/s/Mpc. Physical derivation is deliberately deferred to the companion papers.
**Strengths:** Compact, falsifiable, honestly framed as an empirical identity rather than a derivation.
**Open work:**
- Keep framing as empirical timestamp; resist any "derived" language until a first-principles account exists (the thermodynamic-equilibrium argument lives in P3 and is itself open).
- The quoted H₀ uncertainty is the FIRAS temperature error propagated through the identity (a sharpness-of-map figure, not a confidence interval) — keep this caveat explicit and consistent with P3.

---

### P1 — γ=1 light bending from log-KG (CORE)

**Status:** Deposited (Zenodo + Qeios); Qeios reviews received.
**Content:** The kinematic trap (any real scalar gives γ=0); the Madelung escape (density-dependent sound speed + macroscopic flow); the static-metric pole at α=−1; the Painlevé-Gullstrand flow delivering γ=1; the Bondi self-consistency check; exact photon achromaticity.
**Strengths:**
- Clean kinematic-trap argument; honest identification of the α=−1 pole.
- PG flow argument mathematically tight; γ=1 holds for any barotropic EOS, scoped to irrotational solutions.
- Photon branch is exactly ω = ck to all orders (no granularity dispersion in the continuum theory); deflection and Shapiro delay achromatic, consistent with GW170817.
- Foundations explicitly Bohmian.
**Open / acknowledged:**
- The macroscopic PG flow is shown to be the unique self-consistent irrotational weak-field solution, identified by the framework rather than imposed — but its microscopic origin (collective behavior of N vortex-Gausson solitons) is addressed only partially (P2) and remains the central open derivation.
- Two Qeios reviews raised preferred-frame (2PN) and equivalence-principle questions — spun out as P-PPN-2PN and P-WEP.
**Open work:**
- Draft and post the public Qeios response addressing the received reviews.

---

### P2 — Emergent G from collective PG (CORE)

**Status:** Deposited (Zenodo + Qeios); **two Qeios peer reviews received** (one major-revision/constructive, one minor-revision/recommend-publish); revised in response.
**Content:** Coarse-grained collective acoustic metric of N vortex-Gausson solitons; self-consistency selects the PG flow over the ill-defined static configuration; emergent G_eff ∼ c²/(ξ²ρ₀); Bernoulli confirmation; Planck-scale closure (with P5); numerical PG-attractor + convergence study.
**Strengths:**
- Self-consistency and independent Bernoulli arguments are clean.
- w=−1 now derived as the exact, coupling-independent ratio P/ε at the potential extremum (the same condition giving c_s=c and α=−1) — boxed, with a radiation-gas cross-check.
- Numerical PG-attractor result is honest about scope (stability, not emergence), now backed by a grid-resolution and boundary-sensitivity convergence study (slope −0.500 independent of resolution and domain).
- Two-density notation (order-parameter amplitude vs mass density, with the dimensionful T₀₀/c² map) now stated in a reference table.
**Weaknesses (carried, acknowledged in text):**
- The single-soliton ansatz remains a postulate, not derived; the Planck-scale closure rests on the natural-packing assumption ρ₀ = m_eff n₀ (flagged, routed to P5).
- The continuity constraint is open (candidate mechanisms listed; see P7).
- The simulation tests PG stability, not EOS-specific dynamics.
**Open work:**
- Post the public Qeios responses to both reviewers: concede the ansatz and continuity as open; answer the continuity question with the (negative) jet result from P7's numerical test; answer the "deviations from GR" question with the achromaticity / preferred-frame structure.
- Long term: derive the single-soliton ansatz from the linearized coupled Madelung system (would fix the O(1) prefactor) — likely a paper of its own.

---

### P3 — Cosmology (w=−1, Hubble tension, T_CMB)

**Status:** Deposited (Zenodo).
**Content:** w=−1 from the log EOS (exact ratio derivation); Hubble tension from local vacuum-density variation inside the KBC void; CMB acoustic-peak invariance under c-rescaling (exact); parameter-free T_CMB(α, H₀) matching FIRAS.
**Strengths:**
- Clean alternative to dark energy (w=−1 from the EOS extremum, not a free parameter).
- Specific, calculable Hubble-tension mechanism; the peak-invariance theorem is exact.
- T_CMB prediction lands within the FIRAS band.
**Weaknesses (acknowledged):**
- Ω_γ = α² is adopted as an empirical postulate, not derived; the void density profile and the bulk-reservoir picture are open.
**Open work:**
- Keep Ω_γ = α² labeled empirical; keep H₀ uncertainty aligned with P0.
- Either derive the void profile / feedback or keep it explicitly flagged as open.

---

### P4 — Dark matter from frozen vacuum (CORE FOR ASTROPHYSICS)

**Status:** Polishing; **not yet deposited** — has unresolved issues that must be settled first.
**Content:** Frozen primordial vacuum perturbations replace CDM in three roles (CMB peaks, halos, lensing); a no-go theorem rules out an induced vacuum response (leaving the harder primordial-template origin); |δᵥ| ~ 10⁻⁶ amplified by c² gives Newtonian-strength gravity; SPARC inverse-problem fit across ~112 galaxies.
**Strengths:**
- Real observational engagement (SPARC); the no-go theorem is a genuine strength.
- Concrete mechanism, not a label-swap.
**Blocking issues (flagged, deferred):**
- A sign in the central vacuum-potential relation (Φᵥ vs δᵥ) needs to be nailed down; it propagates into the SPARC inverse and the well-depth claims.
- Two companion cite-keys must be verified to resolve to real, deposited papers (no dangling references).
- Lensing is conceded as an open problem rather than claimed as solved (honest, keep).
**Open work to reach DEPOSITABLE:**
- Resolve the potential-sign question by audit; fix or confirm.
- Verify all cross-references resolve to deposited papers.
- Derive (or explicitly acknowledge) the perturbation spectrum, not just the amplitude.
- Quantitative MOND/ΛCDM null-hypothesis comparison; quantitative Bullet-Cluster discussion.

---

### P5 — Singularity regularization and the emergent Planck scale (CORE)

**Status:** Deposited (Zenodo + Qeios).
**Content:** ξ = ℓ_P from quantum-pressure balance; m_eff ~ m_P from self-consistency; ρ₀ ~ Planck density from G_eff matching; UV cutoff and curvature regularization.
**Strengths:**
- Cleanest derivation in the program; the closure chain (Gausson energy → ρ₀ = m_eff n₀ → G_eff) is dimensionally sound and works entirely in the mass-density sector, never invoking the order-parameter amplitude — so the two-density confusion does not arise here.
- The "two distinct densities" treatment makes the convention explicit; the Planck-scale identifications are concrete.
**Weaknesses (acknowledged):**
- The single-soliton ansatz it anchors is still a postulate (see P2); the natural-packing identification ρ₀ = m_eff n₀ is honest but an assumption.
- Connection to observable physics is indirect.

---

### P6 — Emergent time

**Status:** Drafted; held.
**Content:** Time as phase-accumulation rate; gravitational time dilation as μ(x) variation; arrow of time from condensate non-equilibrium.
**Strengths:** Most philosophically coherent paper; Volovik is the natural ally; can stand alone.
**Weaknesses:** No new predictions; Schwarzschild vs cosmological horizons conflated; twin-paradox derivation incomplete (phase ≠ proper time); Volovik attribution too thin.
**Open work to reach REVIEWABLE:** strengthen Volovik attribution; separate horizon types; resolve the lab-clock-vs-Planck-frequency tension; clean up the twin-paradox derivation.

---

### P7 — Continuity / axial-outflow mechanism (REFRAMING)

**Status:** Not drafted as originally conceived; its central premise has been **tested numerically and not supported.**
**Original premise:** The PG inflow has nonzero divergence and must be balanced; the most attractive candidate was *geometric redirection* — radial inflow continuously re-emitted as a collimated axial (polar-jet) outflow, satisfying continuity globally with no local accumulation, and possibly connecting to astrophysical jets.
**Numerical result (this program's own test):** An axisymmetric log-GPE simulation with a pinned vortex line plus imposed gravitational inflow shows **no spontaneous collimation** at full resolution: the angular mass flux is inward at all polar angles (poles included), the axis is not evacuated, and the winding does not redirect inflow into axial outflow. The geometric-redirection mechanism is therefore **not supported** by the simulation.
**Consequence:** This eliminates the most seductive of the four continuity candidates (the others remain: quasi-steady approximation, two-fluid counterflow, vortex-core absorption). The honest status of the continuity constraint is *open*, with one candidate now experimentally weakened.
**Open work:**
- Decide between (a) writing up the negative result as a short methods note / paragraph folded into P2's open-problems discussion, and (b) testing one of the remaining candidates (two-fluid counterflow is the most tractable).
- Do not present geometric redirection / jets as a prediction; the program's own test argues against it.

---

### P8 — Maxwell from gauged log-KG

**Status:** Deposited (Zenodo); **major restructure complete.**
**Content:** Maxwell's equations from U(1) gauging of the log-KG field; charge quantization Q = ne from vortex topology; c_EM = c_grav = c automatic.
**Restructure (the substantive correction):**
- A no-go result: minimally gauging the *bulk* condensate is untenable — it would give a Planck-scale photon mass (Anderson-Higgs) and a uniform vacuum charge density, both excluded by observation.
- Resolution: the gauge coupling is restricted to the **topological sector** (the charged vortex-Gausson defects), exactly where Q = ne places it; the neutral bulk stays massless and transparent.
- The Meissner / London response is recovered as a property of **charged matter** (superconductors), not of the vacuum.
- Photon branch is exactly ω = ck (consistent with P1), not the previously-stated suppressed dispersion.
**Honest ledger (in §8.1):** the −¼F² kinetic term and the A·J_top coupling are *inputs* (each the unique gauge-invariant choice), not minimal-coupling outputs; the microscopic origin of the topological restriction is the stated open problem; the coupling constant (fine-structure α) is not derived.
**Open work to reach SCIENTIFICALLY COMPLETE:**
- The induced-coupling (Sakharov-style) route to fixing α is the natural next step — see P-EMsim and the strong-field note. Acknowledge α as undetermined until then.

---

### P-EMsim — Emergent 2+1D electrodynamics (simulation)

**Status:** Result obtained; standalone paper planned (companion to P8).
**Content:** A 2D logarithmic-GPE simulation demonstrates emergent electrodynamics in the condensate, quantitatively:
- Bogoliubov dispersion calibration (c_s and the non-relativistic quantum-pressure k⁴ term);
- single-vortex velocity v_θ ∝ 1/r (vorticity ↔ B, Biot-Savart form);
- vortex–antivortex pair energy ∝ ln d (2D Coulomb potential);
- dipole translation speed ∝ 1/d (Coulomb force via the Magnus relation);
- like-sign co-rotation Ω ∝ 1/d² (like-charge repulsion).
**Why it belongs in the program:** P8 establishes that EM must couple to the topological sector; this shows that sector *carries* electrodynamics in the logarithmic condensate specifically. It is the first simulation-based, quantitatively-verified emergent-EM result in the program.
**Scope honesty:** This is a 2+1D demonstration of particle–vortex duality in the log fluid. It does **not** derive A_μ as a collective mode of the 4D single-scalar condensate — degrees-of-freedom counting forbids that (one gapless Goldstone ≠ two photon polarizations), and in 3+1D the phase dualizes to a 2-form, not a vector. The radiative-inspiral (Larmor) analogue is not resolved on accessible timescales and should be dropped or flagged.
**Open work:**
- Write up A1–A5 as the result; state the dof no-go explicitly as the reason the 4D emergent-photon route is closed for the single scalar.
- Optionally pursue the induced-action route (couple A to J_top, integrate out the charged sector with cutoff 1/ℓ_P) as the path to fixing α — shared with P8.

---

### P9 — Variable c from EOS (HIGH RISK)

**Status:** Drafted; held; observationally exposed.
**Content:** δc/c = −U from the sound-speed formula; proposed tests via FRB timing, CMB-LSS residuals, multi-messenger comparisons.
**Weaknesses:** The FRB-as-clock test does not work (frequency-independent offset is unmeasurable for non-repeating FRBs); the Cassini relation to δc/c needs careful analysis; the local-invariance argument needs expansion.
**Open work to reach REVIEWABLE:** rewrite the testable-predictions section; pivot to strong-lensing time delays of multiply-imaged repeating FRBs; verify the Cassini relation rigorously; strengthen local invariance.

---

### P10 — Gravitational invariance of Z₀ (PIVOTING)

**Status:** Drafted; the original μ₀–ε₀ splitting claim is broken; pivot to "why Z₀ is gravitationally invariant."
**Content (after pivot):** the hydrodynamic isomorphism gives δμ/μ = δε/ε at first order, hence δZ₀/Z₀ = 0 — an honest post-diction of measured constancy, with an unobservable O(U²) residual.
**Weaknesses:** no leading-order new prediction; atomic-clock test unmeasurable (~U²).
**Open work:** complete the pivot (new title/abstract); consider merging with P8 into a stronger combined EM paper.

---

### P11 — Quantum Hall (SECONDARY)

**Status:** Drafted; held; lowest priority.
**Content:** vortex-as-electron + cyclotron-as-vorticity; IQHE recovered; Kohn's-theorem self-correction (the strongest content).
**Weaknesses:** no new predictions; the R_K derivation is reverse-engineered; a Bohm-interpretation aside doesn't belong; FQHE underdeveloped.
**Open work:** rewrite or drop the reverse-engineered section; remove the off-topic aside; trim FQHE to a paragraph.

---

### P-inertia — Mass from added-mass / E = mc²

**Status:** Drafted; held.
**Content:** soliton mass = E_v/c² (η = 1); added-mass interpretation of inertia; used by P2 and P5 as load-bearing input.
**Weaknesses:** doesn't derive the particle-mass spectrum; doesn't connect to α; charge section speculative.
**Open work:** verify η=1 is consistent with P5's m_eff ~ m_P (condensate particle vs soliton mass); tighten or remove the charge section; align notation.

---

### P-foundations — Bohmian framework manifesto (FUTURE)

**Status:** Not drafted.
**Planned content:** explicit Bohmian framing; ψ as classical order parameter; preferred rest frame as physical reality; Born rule from quantum equilibrium (Valentini-style); critique of standard QM ontology.
**Why it should exist:** the framing is currently scattered across papers; a dedicated foundations paper is the right vehicle for ontological objections and for engaging the Bohmian community.
**Open work:** survey current Bohmian literature; identify what is *new* vs Holland 1993; state explicit ontological commitments.

---

### P-β — β=1 PPN derivation

**Status:** Drafted (private).
**Content:** β=1 from the O(U²) expansion of the acoustic metric.
**Open questions:** does the second-order derivation go through; Mercury perihelion correct; lunar-laser-ranging bound |β−1| < 10⁻⁴ satisfied.

---

### P-PPN-2PN — Preferred-frame and conservation-law PPN parameters at 2PN

**Status:** Concept; motivated by a Qeios review of P1.
**Content:** At 1PN the framework is Schwarzschild in PG coordinates, so all PPN parameters take GR values by coordinate equivalence. Beyond the bare metric, the order parameter, its phase, the local c_s(ρ), and the matter-substrate coupling could contribute corrections at 2PN that distinguish the framework from GR within the weak-field regime.
**Open questions:**
- Do ψ-phase frame dependences generate non-zero α₁, α₂, α₃ at O((v/c)²)? The solar system's ~370 km/s motion relative to the CMB frame gives (v/c)² ≈ 1.5×10⁻⁶; the α₂ bound (~2×10⁻⁹) rules out any correction at this order by ~760×, so the paper must show such a correction is absent or structurally suppressed.
- Do the conservation-law parameters ζ_i vanish (total-momentum conservation of the collective N-soliton dynamics)?
- Does the preferred-frame structure generate a non-zero Whitehead ξ at galactic-anisotropy level?
**Dependency:** P1, P2, P5 stable; likely the 2PN machinery of P-β or P-foundations; follows P1's public review response.

---

### P-WEP — Composition-dependent matter-condensate coupling and EP bounds

**Status:** Concept; motivated by a Qeios review of P1.
**Content:** Leading-order universality (all matter = topological defects of one condensate → universal acoustic-metric coupling), consistent with MICROSCOPE. The paper would compute the composition-dependent corrections (EM binding, nuclear binding, spin-orbit) and bound them against the EP limit.
**Open questions:**
- Express m_g = E_v/c²; what composition-dependent corrections enter E_v?
- Does EM binding (~10⁻³ of heavy-nucleus mass, varying across the table) couple universally or composition-dependently?
- Does strong-bound mass couple identically to EM-bound mass?
- Can η for the MICROSCOPE material pair be derived explicitly and bounded?
**Dependency:** P1 published; P-inertia stable; likely P8 for the EM-binding analysis; follows P1's review response.

---

### P-strong — Strong-field gravity: beyond the conformally-flat weak-field limit

**Status:** Concept; identified as the program's principal structural gap.
**Why this paper must eventually exist:**
Every gravity result to date lives in the weak field. The acoustic metric is conformally flat, g_ij ∝ δ_ij, carrying **zero Weyl curvature.** GR's most precisely confirmed results require non-trivial Weyl curvature and the full nonlinear field equations:
- binary-pulsar orbital decay (Hulse–Taylor, ~0.2%);
- black-hole ringdown / quasinormal modes;
- compact-binary inspiral–merger–ringdown waveforms (LIGO/Virgo);
- strong lensing and light bending beyond leading PPN;
- strong-field frame-dragging.
The framework currently **cannot compute any of these.** Until the substrate reproduces at least one strong-field number that GR also gets, the program reproduces GR's *weak field* but is not yet an alternative *to GR* where GR is most stringently tested.
**Substantive open questions (increasing difficulty):**
- Does the acoustic metric admit *any* configuration with non-zero Weyl curvature, or is conformal flatness intrinsic to the single-scalar hydrodynamic ansatz?
- Can a time-dependent, non-spherical flow radiate with the correct quadrupole structure, reproducing the Hulse–Taylor decay rate?
- Near a collapsed configuration, does an acoustic horizon form with a perturbation spectrum matching Schwarzschild quasinormal modes?
- Is there a genuine hydrodynamic-breakdown scale (e.g. v → c_s) at which the microscopic theory must take over, and does it coincide with the GR horizon?
**The hard structural point (flag, not resolved):**
Conformal flatness is tied to having a single gapless scalar mode. Weyl curvature carries the two polarizations of the spin-2 graviton. A single-scalar condensate cannot supply a spin-2 sector by the same degrees-of-freedom counting that forbids it from supplying the photon (cf. P8 / P-EMsim). This strongly suggests strong-field gravity — like emergent EM — may require **structure beyond the present single-component order parameter** (a tensor/multi-component condensate, an emergent spin-2 mode, or an induced Einstein–Hilbert term à la Sakharov). The paper's first job is to determine whether the present framework is intrinsically weak-field, or whether a strong-field sector can be extracted.
**What success would buy:** the single highest-value result in the program — a confirmed strong-field number (Hulse–Taylor decay, or a ringdown frequency) would move it from "reproduces the weak field" to "candidate alternative to GR." It is also the natural home for the program's first genuine *departure* from GR, if one exists.
**Dependency:** P1, P2, P5 stable; conceptually coupled to the P8 / P-EMsim degrees-of-freedom analysis; likely requires Sakharov-style induced-action machinery to even be posable.
**Honest assessment:** plausibly the hardest paper in the program, and possibly not achievable within the single-scalar framework. It is listed because its absence is the most important thing the program cannot yet do.

---

## The dependency graph

Boxed papers must be stable before downstream papers can be finalized:

```
                         [P1: γ=1]
                        /         \
                 [P5: Planck]   [P2: G_eff]
                /    |    \        /    \
             P10  P6  P-inertia  P3    P4
                                        |
                                       P7 (continuity; jet route tested-negative)

   [P8: Maxwell] ── P-EMsim (2D duality demo)
        |
       P9 / P10 / P11

   P-PPN-2PN, P-WEP, P-β   ← weak-field higher-order, depend on P1/P2/P5
   P-strong                ← apex hard problem; depends on P1/P2/P5 + P8/P-EMsim dof analysis
   P-foundations           ← eventual capstone
```

**In plain English:**
- P1 anchors the program (γ=1).
- P5 anchors the dimensional foundation (two densities; Planck-scale identifications).
- P2 anchors the G_eff derivation (used by P3, P4).
- P3, P4 lean on P1 + P2 + P5.
- P7 (continuity) depends on P2; its most attractive mechanism is now experimentally weakened.
- P8 (Maxwell) is independent of the gravity-continuity chain and is done; P-EMsim is its simulation companion.
- P-strong and the emergent-EM derivation share one obstruction: a single scalar cannot supply spin ≥ 1.
- P-foundations is the eventual capstone.

---

## Publication strategy

The strategy has shifted from journal-first to **deposit-and-open-review.**

**Channel:** Zenodo (archival + versioned DOIs) and Qeios (open, citable, public peer review). A *Foundations of Physics* cold-submission of the core/cosmology papers produced desk rejections without review; that route is not the current path. Qeios reviews (P1, P2) are the real validation signal and the priority to respond to.

**Current focus:**
- Respond publicly to the P2 reviews (Bose, Siddiqa) and the P1 reviews; revisions for these are largely done.
- Bring P4 to depositable (resolve the potential-sign and cross-reference issues first).
- Write up P-EMsim (the 2D emergent-electrodynamics result) as a standalone companion to P8.

**Near-term:**
- Fold the P7 negative jet result honestly into P2's open-problems discussion (or a short note).
- Keep the website redirects and Zenodo deposits in sync with the latest corrected papers.

**Longer-term, only when ready:**
- P6 (emergent time), P10 (revised, possibly merged with P8), P11 (quantum Hall, lowest priority).
- P9 (variable c) — observationally risky; only when a workable test is in hand.
- P-PPN-2PN, P-WEP, P-β — weak-field higher-order, after the core reviews settle.
- P-strong — the hardest and highest-value open problem; attempt only with the right machinery.
- P-foundations — capstone manifesto.

**Credibility criterion:** the program's standing rests on genuine external review of at least one core paper (P1, P2, or P5). Qeios is now providing exactly that; the job is to engage it well.

---

## Development priority

This is the recommended order in which to spend effort, ranked by *value per unit difficulty given the current state* — not by ambition. The principle: finish what is nearly done and externally visible before opening new fronts, and put the one genuinely program-defining problem (P-strong) where it belongs — important, but not ahead of the cheap closeable wins.

**Tier 1 — finish what is essentially done (days, not weeks).**
1. **Public Qeios responses to the P2 and P1 reviews.** Highest value per effort: the reviews are in, the revisions are largely made, and a visible, substantive reply is what converts "deposited preprint" into "engaged in real peer review." This is the single most credibility-moving action available.
2. **P-EMsim write-up.** The 2D emergent-electrodynamics result is already obtained and verified (A1–A5). Writing it up is mostly exposition, and it materially strengthens P8. Low risk, near-term, real new content.
3. **Fold the P7 negative jet result into P2's open-problems note.** Trivial effort, and it is exactly the honesty the program runs on; do it while the result is fresh.

**Tier 2 — close the one paper that is blocked on real issues.**
4. **P4 to depositable.** It has genuine observational content (SPARC) and a real no-go theorem, but it is blocked on a potential-sign audit and a cross-reference check. Resolve those *first* (they are correctness issues, not polish), then deposit. Do not deposit P4 until the sign question is settled — depositing a sign-ambiguous central relation would be the opposite of the program's discipline.

**Tier 3 — the high-value hard problem.**
5. **P-strong (strong-field gravity).** This is the problem that decides whether the program is a GR *alternative* or a weak-field *reinterpretation*. It outranks every remaining secondary paper in importance. But it is also the hardest, plausibly not solvable within the single-scalar framework, and depends on the P8/P-EMsim degrees-of-freedom analysis being clear. So it sits *after* the cheap closeable wins (which cost little and buy credibility) but *ahead* of the low-value drafted-but-held papers. The first concrete step is small and worth doing soon: determine whether the acoustic metric admits *any* non-zero Weyl curvature, or whether conformal flatness is intrinsic — that single question decides whether P-strong is a paper or a no-go.

**Tier 4 — weak-field rigor, when the core reviews settle.**
6. **P-PPN-2PN and P-WEP.** These answer specific reviewer questions on P1 and are well-posed. They are worth doing once P1's review cycle is closed, because they convert "consistent with the bounds" into "computed against the bounds."
7. **P-β.** Complete the β=1 second-order derivation; it is the natural companion to P-PPN-2PN.

**Tier 5 — drafted-but-held, lower value.**
8. **P6 (emergent time)** — philosophically coherent, no new predictions; release when polished.
9. **P10 (Z₀ invariance, revised)** — consider merging into a combined EM paper with P8 rather than standalone.
10. **P9 (variable c)** — observationally risky; do only when a workable test (strong-lensing time delays of repeating FRBs) is actually in hand.
11. **P11 (quantum Hall)** — lowest priority; only if everything else is done.

**Tier 6 — capstone.**
12. **P-foundations.** Write the manifesto last, once the program's actual results and open problems are settled enough that the foundational claims are backed by delivered physics rather than promises.

**The one ordering rule worth stating explicitly:** never let P-strong (or any hard, open-ended problem) become the reason Tier-1 closeable wins go unfinished. The cheap, visible, honest steps compound credibility; the hard problem is where credibility is *spent*. Bank the former before drawing on the latter.

---

## Completeness criteria

A paper is **scientifically complete** when:

1. All claims dimensionally consistent.
2. All cited equations resolve to unambiguous mathematical statements.
3. Internal cross-references compile clean.
4. External cross-references point to stable URLs (deposited papers only).
5. The paper says explicitly what it does NOT establish.
6. At least one falsifiable prediction or post-diction is identified.
7. The Bohmian framing is consistent with the rest of the program.
8. Acknowledgments cite Madelung, Bohm, de Broglie at minimum (Holland for foundations).
9. AI-tool disclosure present.
10. Compile produces no warnings, no undefined references.

A paper is **deposit/submission-ready** when scientifically complete AND:

11. Positioning identified (which venue, what claim).
12. Response to any prior referee report drafted (if applicable).
13. All figures regenerated from final code, consistent style.
14. No claims that overreach the actual derivation.
15. No references to unfixed companion papers (or only to ones with stable URLs).

The program is an **established research line** (not "done") when:

- Core papers (P1, P2, P5) reviewed/published.
- Application papers (P3, P4, P-inertia) public and reviewed.
- Foundations paper drafted.
- At least one falsifiable prediction observationally tested (success or failure).

The program is **never** complete in the sense of finished. New papers can always be added.

---

## Risk register

**Risk 1: Journal gatekeeping for an unaffiliated author.**
Realized: desk rejections from *Foundations of Physics* without review. Mitigation (in effect): Zenodo + Qeios for archival and genuine open peer review; treat indexed-journal publication as a later, optional step once a core paper has external review behind it.

**Risk 2: A falsifiable prediction fails observationally (e.g. P9).**
Mitigation: frame falsifiability up front. A failed test *constrains* the framework, it does not destroy it — only the specific prediction falls; the rest stands.

**Risk 3: The single-soliton ansatz turns out wrong on careful derivation.**
Mitigation: P2/P5 label it an ansatz explicitly. A different derived form would require revision but the narrative (collective PG + emergent G) survives.

**Risk 4: A proposed mechanism fails its own numerical test.**
Realized and handled well: the geometric-redirection / polar-jet continuity mechanism was tested (axisymmetric log-GPE) and **not supported.** This is recorded as a clean negative result, the candidate is dropped, and the continuity constraint is stated as open — exactly the intended discipline.

**Risk 5: The framework is intrinsically weak-field.**
Open: the conformal-flatness / spin-2 obstruction (P-strong) may mean strong-field gravity is not reachable within the single-scalar order parameter. Mitigation: name it (P-strong), and treat an enlarged order parameter / induced-action route as the contingency rather than assuming the strong field will emerge for free.

**Risk 6: Program loses momentum after a setback.**
Mitigation: this document. Treat each rejection or negative result as a single data point, not a verdict. Continue on parallel tracks.

---

## Standing rules for the program

1. **Honesty over impressiveness.** Every claim must be accurate. When you don't know, say so. When something is an ansatz, label it as such.
2. **Cross-references must be live.** Never cite a paper that doesn't exist or whose corrections we haven't applied.
3. **Dimensional consistency is non-negotiable.** Every formula gets units checked before publication.
4. **Don't fight referees on philosophy; fight them on math.** Adjust framing, don't retract correct physics.
5. **Bohmian foundations stays explicit.** Don't drift back to SVT or analogue-gravity framing under pressure.
6. **The CMB rest frame is a real physical preferred frame.** Don't apologize for this.
7. **Old public versions are immutable record.** Don't retroactively edit; corrections go in new deposits.
8. **Let the simulations and the math say no.** A negative result, honestly reported, is a contribution — not a failure to hide.

---

## Per-paper checklist template

When advancing a paper toward public deposit, walk this checklist:

```
□ Dimensional consistency verified
□ Sound-speed formula matches the program convention: c_s² = c²/[2 ln(ρ̄/ρ_c) + 3]
□ Order-parameter amplitude vs mass density distinguished where relevant (dimensionful T₀₀/c² map, not an O(1) constant)
□ G_eff form is c²/(ξ²ρ₀) where it appears
□ ρ₀ is the Planck-scale mass density (~10⁹⁶ kg/m³) in the gravitational formulae
□ w=−1, where it appears, is the exact ratio P/ε at the potential extremum (b cancels), not a b-normalization
□ All companion cross-references point to stable URLs of deposited papers
□ Bohmian framing present
□ Acknowledgments cite Madelung, Bohm, de Broglie, Holland
□ AI-tool disclosure present
□ Date updated to current month/year (month + year, no day)
□ Title is accurate (not aspirational)
□ Abstract claims match what the paper actually establishes
□ Open-problems section explicitly enumerates what is NOT done
□ Compile is clean (no warnings, no undefined refs)
```

When the paper is being deposited as a new version of an existing record, additionally:

```
□ Version note states what changed, honestly (corrections labeled as corrections)
□ Any prior referee points addressed or explicitly deferred
□ All figures regenerated from final code, consistent style
□ No overreaching claims; no references to unfixed companions
```

---

## Closing note

This document is a living artifact. Update it after every major revision: when a paper changes status, change it here; when a new paper joins the program, add it; when something believed turns out wrong, record the correction. A research program that doesn't know its own state gets exhausted by its own complexity. This document exists so that doesn't happen.

---

*Last updated: see git log of this file*
