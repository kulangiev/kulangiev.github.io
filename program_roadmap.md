# Logarithmic Superfluid Vacuum — Research Program Roadmap

**Author:** B. B. Kulangiev
**Status:** Active multi-paper research program
**Methodology:** Bohmian/deterministic foundations of physics; emergent gravity, electromagnetism, and inertia from a relativistic logarithmic order parameter

---

## Aim

The aim is to identify true mechanisms of nature. Not to publish, not to accumulate credentials, not to win priority. Publication venues are instruments in service of that aim and are chosen accordingly; none of them is a goal.

The horizon is open-ended. The work continues as long as it takes, and recognition arriving late — or after the author's lifetime — is an acceptable outcome. This is a stated premise, not a consolation, and it has concrete consequences recorded throughout this document:

- **The archive matters more than any single paper.** If the work is to be useful to someone arriving later, it must be legible without the author present to explain it. Retractions must be explicit, corrections stated, and the reasoning reconstructable from the deposited record alone.
- **There are no external deadlines.** No journal calendar forces coherence. The program must supply its own forcing function — see *Drops*.
- **Negative results are first-class.** A region removed from the hypothesis space is knowledge. Under a prestige-driven aim, no-gos are a cost; under this aim, they are output.

---

## Status update — December 2026

This section takes precedence over older entries below, which were last revised in July 2026.

**Direction.** The tensor-medium program is now the main line. The superfluid papers are its foundations.

| ID | Title (abbreviated) | State |
|---|---|---|
| T1 | Sign of the induced Newton constant | Deposited 13 Oct 2026 |
| T2 | What a medium must be to produce gravity | v6 deposited 19 Dec 2026 |
| T3 | Running dilaton in the IKKT model | Deposited 20 Nov 2026 |
| P1 | Light bending | v24 deposited. **γ = 1 from the inflow is superseded**; negative results stand |
| P2 | Collective flow and G | v23 deposited. **Superseded in part** with P1 |
| P3 | Cosmology | v22 deposited. Citations to retracted P4 removed; review dependence on P1 |
| P4 | Static density no-go | Deposited 5 Aug 2026 with retraction notice |
| P6 | Emergent time | v5 deposited 6 Aug 2026 |
| P8 | Electromagnetism | v13 deposited 7 Aug 2026. Charge quantization withdrawn; review dependence on P1 |
| P9 | Variable c | v5 deposited 8 Aug 2026. Solar-system argument depends on P1; review |
| P13, P14 | No-go theorems | Deposited July 2026. Reword P13's statement that the flowing metric is exactly Schwarzschild |
| P15 | Demixing | Deposited 21 Jul 2026. Register item D3 is answered in the paper: the charge is ΔN/a², not energy |

### D7 — The inflow does not give γ = 1 in the relativistic fluid

**Established:** 30 December 2026. Script: `papers/paper_1/flow_channel_consistency_check.py`.

- The exact relativistic acoustic metric is (ρ/c_s)[η + (1 − c_s²/c²) u u]. At c_s = c, the program's background value, the flow term vanishes.
- For c_s < c, with the Bernoulli density response kept, γ = (1 − c_s²/c²)/(3 − c_s²/c²). This tends to 1/3 as c_s → 0 and to 0 as c_s → c, and is never 1.
- With P2's own depletion ε = −2U at α = −1, the papers' formulas give γ = −1. The depletion drops out of the time component but not the spatial part.
- γ = 1 is recovered only if the density is held uniform by hand and c_s < c.

**Consequence.** P7 and Drop 2, which aimed to sustain the inflow, lose their motivation and should be reconsidered.

**Next actions:** new versions of P1 and P2 with a notice; review P3, P8, P9 and P13 for dependence on the inflow.

---

## Program statement

The vacuum is a deterministic relativistic superfluid described by a complex order parameter ψ(x,t) obeying a logarithmic Klein-Gordon equation. Spacetime, gravity, electromagnetism, mass, charge, and time emerge as hydrodynamic consequences of this substrate. The methodological commitments are:

1. **Classical-field ontology.** ψ is a real physical field, not a quantum-mechanical wavefunction. |ψ|² is a number density, not a probability density.
2. **Deterministic substrate.** Quantum probabilities are epistemic; the underlying dynamics is deterministic Madelung-Bohm hydrodynamics.
3. **Preferred rest frame.** The condensate defines a physical preferred frame, identified with the cosmic vacuum frame (CMB rest frame). Lorentz invariance is emergent for fluctuations.
4. **Effective-theory status.** The framework is treated as classical effective field theory; the underlying UV-complete quantum theory is unspecified.
5. **Bohmian heritage.** The work draws on Madelung (1927), de Broglie (1927), Bohm (1952), and Holland (1993). It is *not* an extension of Zloshchastiev's Superfluid Vacuum Theory program, which derives gravity from non-relativistic quantum mechanics.

No paper is expected to be the "last word"; each contributes a piece of the picture.

---

## Drops

**A drop is a set of papers claimed to be mutually consistent, published together as the current best state of the program.** The website (`index.html`) displays exactly one drop at any moment.

This is the program's primary organizing unit, and its primary quality gate.

**Why a drop is stronger than a paper.** Individual correctness is not sufficient for a research program. P1 and P4 were each internally coherent for months while asserting contradictory things about whether a static density perturbation sources a first-order potential — P1 needed the decoupling, P4 needed the coupling. Nothing in a per-paper review catches that. Assembling a claimed-consistent set forces the pairwise comparison, which is where cross-paper contradictions surface.

**Drop gate.** Before a drop is published, every member must pass the per-paper checklist, *and* the set must pass:

```
□ No two papers assert contradictory results
□ Every cross-reference resolves to a paper in this drop or to a stable external DOI
□ Shared quantities agree numerically and in convention across all members
   (sound speed, α, γ_static, conformal prefactor, G_eff, ρ₀, ξ)
□ No member cites a retracted or superseded result — including within the drop
□ Every no-go in the drop is respected by every constructive paper in the drop
□ The drop's scope statement says what the set does NOT establish
```

**A paper may be excluded from a drop without being wrong.** A paper whose consistency with the current set is unverified is held, not published. Exclusion is not a judgment.

**Drop cadence is the substitute for journal deadlines.** With no external calendar, the drop is what forces periodic reconciliation. A program that never assembles a drop accumulates silent contradictions indefinitely — this is Risk 6, and the drop is its main mitigation.

**Each drop is versioned and dated.** Superseded drops are not deleted; the record of how the understanding evolved is part of the archive.

### Current drop — status

**Not yet assembled.** The most recent cycle produced a retraction (P4) and a correction to a core paper (P1), so any previously implied set is stale. Assembling Drop 1 is the current priority.

**Candidate members for Drop 1:** P1 (v24), P2 (v21, after patches), P4-no-go, P5, P8, and the constraint papers P13/P14 if they pass the gate. P15 is blocked pending register item D3. P3 is blocked pending the cross-paper audit.

---

## Release and deposit

**Zenodo is primary.** All papers are deposited on Zenodo with concept DOIs, giving a stable citable identifier across versions. This is the archive of record — the thing that must remain legible to a reader arriving without context.

**Qeios is secondary, and its purpose is adversarial review.** Post there because reviews are promised and sometimes delivered. The value is a hostile reader finding errors, not a credential. Worth emphasizing precisely because the program's aim is not prestige: dropping prestige-chasing must not become an excuse to drop external checking. The two are separable and only one is being discarded.

**Evidence from the current cycle:** the Qeios review of P2 was *wrong* on its two headline objections (it misread the sound speed as containing ln²). It nonetheless forced a check of §7.2 that found a numerical error of ~7×10⁵, and a check of §5.1 that found a false claim about linear response. A wrong review that triggers a real audit has done its job.

**ResearchHub is optional and used for the same reason** — post when it might attract review. The paper track has otherwise moved to Zenodo.

**Journals** are not part of the primary path. Submit when a specific journal offers something the deposit path does not — usually rigorous refereeing in a relevant specialty. Foundations of Physics remains the natural fit for the Bohmian framing; SVT-aligned venues (e.g. Gravitation & Cosmology) remain a poor fit unless framing is deliberately adjusted.

**Deposit hygiene.** When a new version corrects an error in a prior version, say so in the Zenodo version notes. A reader who saw the earlier version is entitled to know which claim moved, and stating that the *conclusions* survive is to the program's advantage. 

**Changelogs live in the record, not the manuscript.** Papers stay in classic
format — no changelog blocks, no version banners in the body. The correction
history is metadata and belongs with the record.

Two independent hosts, chosen for uncorrelated failure modes rather than
durability:

1. **Zenodo Description** — per-version and editable. Zenodo has no field
   named "version notes," but each new version is a separate record with its
   own Description, which is where changelogs conventionally go; an Additional
   Notes field also exists. Zenodo auto-displays a "newer version available"
   banner on superseded records, so the pointer is handled — the substance is
   not. Metadata on published records stays editable without creating a new
   version, so superseded records can be annotated retroactively.
2. **kulangiev.github.io** — a program-wide changelog page. This is the
   stronger of the two: a single page showing every correction across every
   paper in chronological order, which per-record descriptions structurally
   cannot. It is also git-backed, so the changelog itself is version-controlled
   and mirrorable.

Qeios has a dedicated field; use it where a paper is posted there.

**What a notice must contain.** Name the claim that moved, state what did
*not* change, point at the section holding the corrected argument. "Minor
corrections" is worse than nothing — it signals a change without letting the
reader locate it.

Template:

> "Corrects the sign of the static PPN parameter to γ = (α−1)/(α+1); Fig. 3 regenerated. The pole at α = −1 and all conclusions regarding the Painlevé-Gullstrand channel are unchanged."

**One requirement on the manuscript itself, and only one:** every paper
carries its concept DOI in the title block or footer. This is standard
preprint practice and costs nothing in format. Without it, a loose PDF has no
route back to the record where its correction history lives, and the
redundancy above does not reach the reader who most needs it.

**Retractions get the same treatment.**

---

## Program development rule

**Understanding evolves through the next paper, not the next revision.**

A paper is a dated artifact recording what was understood when it was written. Retro-fitting later understanding into an earlier paper destroys the record of how the understanding developed — which is precisely what a careful reader uses to judge whether the work was reasoning or fitting. This matters more, not less, under a long-horizon archival aim.

**A paper is revised only when one of the following holds:**

1. **A review has been received.** Respond at *that paper's* understanding level — not at the program's current level. If the referee asks a question the paper cannot answer, say so and name the paper that will; do not import a later result to manufacture an answer.
2. **The paper asserts something now known to be false.** Two subcases, both revised:
   - **(a) Outright error.** Wrong at any understanding level — a sign, a factor, a dimensional slip. Example: P1's γ_static sign; P2 §7.2's 7×10⁵ error.
   - **(b) Superseded claim.** Plausible when written, since disproved by later work. Example: P4's Φ_v = c²δ_v; P2 §5.1's "1/r follows from linear response."
3. **Drop-gate failure.** A paper contradicting another member of the drop it is being assembled into must be reconciled — one of the two is wrong, and the drop cannot ship until it is settled.

**A paper is NOT revised when later work merely sharpens a claim it already makes honestly.** If the paper says "this is an open problem" and later work proves the problem harder, the paper stands. Example: the PG maintenance dichotomy sharpens P2 §7.2 without falsifying it — §7.2 already says continuity is unresolved. That result belongs in the next paper.

**Test:** revise when the paper asserts something we know to be false, not when we merely know more.

**Consequence:** every deferred insight must be registered (see below) or it evaporates.

---

## Master paper list

| ID | Title (abbreviated) | State | Drop 1 candidate? |
|---|---|---|---|
| P0 | Ωγ ≈ α² coincidence | Drafted; deposited | No — audit + purpose unresolved |
| P1 | γ=1 light bending from log-KG | **v24**, γ_static corrected, Fig. 3 regenerated; Qeios review received | **Yes** |
| P2 | Emergent G from collective PG | **v20** deposited (Zenodo + Qeios INA4A7); review received 20 Jul 2026; **v21 patches drafted, not applied** | **Yes, after v21** |
| P3 | Cosmology (w=−1, Hubble tension, T_CMB) | Deposited | Blocked — cross-paper audit |
| P4 | ~~Dark matter from frozen vacuum~~ → **The static density channel cannot source gravity** | **RETRACTED AND CONVERTED.** `paper_4_nogo_v1.tex`, compiles clean (9 pp). Not yet deposited | **Yes** |
| P5 | Singularity regularization and the emergent Planck scale | v16; deposited | **Yes** |
| P6 | Emergent time | v4 drafted; held | No — open issues below |
| P7 | **Two-fluid continuity and PG maintenance** *(re-scoped)* | Concept | No — this is the next constructive paper |
| P8 | Maxwell from gauged log-KG | v11 | **Yes, after polish** |
| P9 | Variable c from EOS | v4, fully rewritten | Probable — see Eq. (7) note |
| P10 | Gravitational invariance of Z₀ | v9, broken claim; pivoting | No |
| P11 | Quantum Hall from log-condensate | v4 drafted | No |
| P13 | No-go paper 1 | v3, patches applied | Yes, pending gate check |
| P14 | No-go paper 2 — Architecture II exclusion funnel | v2 | Yes, pending gate check |
| P15 | Demixing attraction — sub-gravitational fifth force | v1 | **Blocked — register D3** |
| P-inertia | m = E_v/c² from added mass | v2 drafted | No |
| P-foundations | Bohmian framework manifesto | Not drafted | No |
| P-β | β=1 PPN derivation | Drafted (private) | No |
| P-PPN-2PN | Preferred-frame and conservation-law PPN at 2PN | Concept (Qeios K2 on P1) | No |
| P-WEP | Composition-dependent coupling and MICROSCOPE bounds | Concept (Qeios K3 on P1) | No |


---

## Status definitions

- **DRAFTED** — TeX exists, derivations sketched, may have errors
- **DIMENSIONALLY CONSISTENT** — all equations have correct units; major bugs cleared
- **INTERNALLY COHERENT** — no contradictions with other papers; cross-references resolve
- **REVIEWABLE** — quality sufficient for an external referee to evaluate; no obvious overclaims
- **DEPOSITED** — on Zenodo with a concept DOI
- **IN DROP** — passed the drop gate; published as part of the current claimed-consistent set
- **RETRACTED** — the central claim is disproved by later work in the program; withdrawn or converted

Advancement is irreversible, with RETRACTED the exception — handled by conversion, not deletion. The retraction states the error explicitly and inherits whatever survives.

---

## Deferred results register

Results established but not yet placed in a paper. **This register exists because of the program development rule:** deferring an insight without recording it is the same as losing it. Every entry names a target paper. *Deposit this with the roadmap — it is the part of the archive explaining what was known but unplaced.*

### D1 — The PG maintenance dichotomy

**Established:** July 2026, symbolically verified.

The PG metric form and steady continuity cannot both hold in a single barotropic fluid without a sink. Sharp dichotomy, no middle ground:

- Assume ρ̄ ≈ const (what the PG acoustic-metric form requires) → mass flux 4πr²ρ₀v ∝ r^(3/2); steady continuity violated.
- Impose steady continuity → ρ ∝ r^(−3/2); with α = −1 this gives c_s ∝ r^(3/2), so the conformal factor ρ/c_s ∝ r^(−3) and the PG metric form breaks.

**Root cause, worth stating explicitly wherever this lands:** in GR, Painlevé-Gullstrand coordinates describe a *vacuum* solution — the "flow" is the coordinate artifact of free-falling observers and nothing is transported. In an acoustic framework the flow is actual fluid motion carrying actual mass. Reproducing Schwarzschild therefore demands continuous consumption of the condensate at a rate growing as r^(3/2), which Schwarzschild itself does not require. That asymmetry is the origin of the continuity constraint, not incidental bookkeeping.

**Proportionate reading:** not a refutation. Two-fluid counterflow still closes it, with a normal component carrying the compensating outward current at zero net mass flux. But that is a *foundational commitment* — the vacuum becomes at minimum a two-component system, touching P1 and P5's single-condensate framing, not only P2 §7.2.

**Why deferred, not patched:** category (c). P2 §7.2 already states continuity is open; P1 is silent on maintenance (it addresses only whether Bondi *produces* the profile, not whether it can be *sustained*), and silence is not error.

**Target paper: P7** (re-scoped as the two-fluid continuity paper).

### D2 — Bimetric caveat on the acoustic metric

**Established:** July 2026, during the P4 retraction.

The acoustic metric Ω² = ρ/c_s is derived for linearized *phase* fluctuations — the gapless sector. Whether the centre of mass of a *massive soliton* follows geodesics of the same metric requires separate argument. If not, the framework is bimetric, with distinct effective geometries for matter and light — generically EP-violating and tightly constrained by MICROSCOPE.

Recorded in the P4 no-go's Discussion as a constraint on evasions of Theorem 3, but not derived. A genuine open question, not merely a caveat.

**Target paper:** P-WEP, or whichever paper first treats soliton motion rather than phase-fluctuation propagation.

### D3 — The demixing charge question

**Established:** July 2026, unresolved. **Blocks P15.**

P15's demixing attraction cannot simultaneously be "universal," "composition-dependent," and "MICROSCOPE-bounded." Universality (coupling to total mass-energy, EP-respecting) and composition-dependence (EP-violating) are opposites, and MICROSCOPE bites only on the second. The fork:

- Charge tracks mass-energy exactly → the force renormalizes G_eff, is not separately detectable, MICROSCOPE says nothing. Not a new sector; a correction to G.
- Charge tracks something else (particle number, baryon number) → genuine fifth force, EP-violating, MICROSCOPE-constrained. But then "universal" is the wrong word.

**Action:** determine which charge the mechanism couples to; fix the language accordingly. This decides whether P15 is constructive new content or a relabelling of G.

**Target paper:** P15 itself, before deposit.

### D4 — Spin-2 cannot live in the matter sector

**Established:** July 2026, symbolically verified.

For an F=1 nematic (polar) condensate with uniaxial vacuum, the Goldstone sector is pure helicity ±1. Explicit decomposition of δQ_ij at linear order in the director tilt gives zero in the helicity ±2 slots; helicity ±2 appears only at *second* order — a gapped quadrupolar amplitude mode, not a Goldstone.

**Transferable insight:** the tensor rank of the order parameter does not set the helicity of its Goldstones. A uniaxial vacuum freezes the l=2 directions of Q; only the axis tilt (l=1) is soft.

**The two escapes, and why neither delivers a graviton:** genuine helicity-2 Goldstones require either an F=2 spinor with a *biaxial* nematic vacuum, or spin-orbit-locked matrix order (³He-A type A_{αi}). Both host helicity-2 soft modes. Neither gives Einstein dynamics: Weinberg-Witten is evaded only because emergent Lorentz invariance is not the microscopic symmetry, placing the framework in exactly the ³He-A situation Volovik analysed — induced spin-2 dynamics that are cutoff-dependent, non-covariant, with a large induced Λ and wrong-coefficient curvature terms. A helicity-2 spin wave is not a graviton.

**Consequence:** if spin-2 exists at all it must be a fluctuation of the *emergent acoustic metric*, not a matter-sector mode. Compatible with "physical spacetime is flat" — it is where analogue spin-2 always lived — but it inherits the open problem that acoustic-metric fluctuations are slaved to the fluid variables and carry no independent Einstein-Hilbert dynamics.

**Target paper:** a short no-go note, or a section in whichever paper next addresses the tensor sector.

### D5 — Derived results available for citation

Established this cycle, verified symbolically, currently living only in P4-no-go. Any future paper needing them can cite rather than re-derive:

- **Conformal prefactor of the relativistic acoustic metric:** Ω² = ρ/c_s in D=4, generated by the determinant identity f^μν = √−G G^μν with no residual freedom. Exponents are dimension-dependent (D=5 gives ρ^(2/3)c_s^(−2/3)); 3+1 is the case where the relativistic result coincides with the non-relativistic Unruh form.
- **EOS identity:** α = −c_s²/c² exactly for the logarithmic EOS. Hence 1+α = 1 − c_s²/c², vanishing at background — the origin of the α = −1 decoupling.
- **Static PPN parameter:** γ_static = (α−1)/(α+1), equal to 1 for *no* value of α. Cross-checked at α = 0 against Nordström (γ = −1) and against the deflection factor 1+γ = 2α/(α+1) → 0.
- **Weak-field split:** Φ = ½(1+α)δ_v, Ψ = ½(α−1)δ_v, n−1 = −αδ_v. The refractive index is independent of the conformal prefactor.
- **PG buildup rate:** (∇·v)(r/v) = 3/2 exactly, independent of M, r, and the EOS.

**Verification scripts:** `relativistic_acoustic_prefactor.py`, `acoustic_metric_weakfield_lensing.py`, `static_channel_nogo_verification.py`, `p2_continuity_check.py`. *Deposit these with the drop — a result whose verification cannot be re-run is a weaker archival object than one whose can.*

---

## Per-paper tracking

> **Staleness warning.** Entries for papers not touched in the current cycle (P0, P3, P5, P6, P8–P11, P-inertia, P-β) were written against much earlier versions and may describe version numbers that no longer exist. Their *substantive* content — strengths, weaknesses, open work — is largely still accurate. Do not trust the "State:" line of an untouched entry.

### P0 — Ωγ ≈ α² coincidence

**State:** Drafted, short letter format.
**Content:** the numerical coincidence Ωγ ≈ α² noted as a possible signature of EM-gravity coupling.
**Strengths:** compact, falsifiable (depends on precise Ωγ measurement).
**Weaknesses:** a numerical observation, not a derivation. Risks being read as numerology.
**Open work:** add an explicit framework prediction, not just "intriguing coincidence"; decide whether this paper should exist at all, or fold into P3 / P8; **check for citations to P4's retracted result.**

---

### P1 — γ=1 light bending from log-KG (CORE)

**State:** v24. γ_static sign correction applied; Fig. 3 regenerated from corrected `paper1_figures.py`.

**The correction, for the record.** γ is not the ratio of *fractional* metric changes (δg_rr/g_rr)/(δg_tt/g_tt); that identification holds only when both components share a sign. Since g_tt < 0 and g_rr > 0, one sign flip was dropped. Correctly: 2U = −(δg_tt/g_tt) = −(1+α)ε and 2γU = +(δg_rr/g_rr) = (1−α)ε.

**The correction strengthens the paper.** With the correct sign, γ_static = 1 has *no* solution for any α — the static density channel cannot reproduce GR deflection under any barotropic EOS. The old form admitted a spurious solution at α = 0 which the paper then had to argue away separately; that auxiliary argument is now unnecessary. Two cross-checks that previously failed silently now pass: Nordström at α = 0 (γ = −1, as P1's own Sec. 1 cites), and the deflection factor vanishing at α = 0.

**Also corrected:** P1 previously claimed the static acoustic metric is conformally flat in general. It is conformally flat only for spatially *constant* c_s. This false claim was inherited by P4 and used there to argue static wells produce no deflection at all.

**Unchanged:** the pole at α = −1, the PG/Schwarzschild identity, γ = 1 for the flowing metric, achromaticity, the Bondi self-consistency result.

**Strengths:** clean kinematic-trap argument; α = −1 pole identified honestly; PG flow argument mathematically tight; foundations explicitly Bohmian; static channel now excluded *universally*, not merely at the pole.

**Weaknesses:**
- The microscopic origin of the macroscopic flow (collective behaviour of N vortex-Gausson solitons) remains the natural next derivation
- **Maintenance vs production.** P1 addresses whether the PG profile is *produced* (Bondi) but not whether it can be *sustained* (register D1). Not an error — silent, not wrong — but the next paper touching PG flow should close it.

**Decision taken:** line 401's closing sentence ("selects the flowing solution as the unique physically admissible weak-field configuration") **stays as written.** "Admissible" is read as *the self-consistency loop closes*, which the dichotomy does not touch.

**Open work:** respond to the Qeios review (K2 preferred-frame, K3 WEP — spawned P-PPN-2PN and P-WEP as concepts).

---

### P2 — Emergent G from collective PG (CORE)

**State:** v20 deposited. **Qeios review received 20 July 2026.** v21 patches drafted (`P2_v20_to_v21_patches.md`), not yet applied.

**Version reconciliation (settled).** The Qeios posting INA4A7 ("Preprint v2", 1 July 2026) *is* v20 — verified by identical section structure (8 sections, 20 subsections, one-to-one), identical 13-item reference list, and equation numbering matching the referee's citations. Zenodo and Qeios are in sync.

**The review: what it got wrong.** The referee reads the sound speed as c_s² = c²/[2ln²(ρ̄/ρ_c)+3]. Character-level inspection of the posted PDF proves it prints `2ln(...)`: the coefficient 2 is full-size (9.82pt) on the baseline, with no raised superscript glyph between `n` and `(` — every genuine superscript on that line renders at 6.94pt raised. Objections 1 and 2 are entirely downstream of this. Their arithmetic *given* ln² is flawless (c_s² = c²/5, cap at c/√3, α finite and positive, no real solution to α = −1); the transcription is not.

**Why it happened, and why it is our fault.** Eq. (8) is the *enthalpy*, h = ½ln[2ln(ρ̄/ρ_c)+3]c², which genuinely contains a nested logarithm. The sound speed is unnumbered inline text in the preceding "where…" clause. The most load-bearing equation in the paper sits inline directly above a displayed equation beginning `ln[2ln`.

**The review: what it got right.**
- *1/r falloff is postulated.* Correct, and worse than stated — static linear response gives a *screened* Poisson equation with range L* = ξ/√2, so 1/r cannot come from that channel at all.
- *Continuity.* Correct, and checking it exposed a ~7×10⁵ numerical error in §7.2.

**Errors found while checking the review:**
- §7.2 claimed δρ/ρ₀ ~ U ~ 10⁻⁶ per free-fall time. Correct value: exactly **3/2** per dynamical time — (∇·v)(r/v) = (3/2)(v/r)(r/v) = 3/2, independent of M, r, and the EOS. The density evacuates on a dynamical time (~19 min at the solar limb), not cosmologically.
- §5.1 asserted the 1/r potential "follows from the linear-response structure of the condensate." False — linear response is screened.

**v21 patch set (drafted):**
- **01** — promote c_s² to a numbered equation; derive α = −1 from V′(ρ̄₀) = 0 in place. Presentational; also answers the referee's request to establish α = −1 within P2 rather than by pointer to P1. *Shifts downstream equation numbers by +3 — flag in the response letter.*
- **02** — §5.1: replace the false linear-response claim with the screened-Poisson result; state explicitly that 1/r must originate in the flow channel.
- **03** — §7.2: correct the buildup estimate to 3/2, stating the prior error explicitly.
- **04** — §7.2: revised tally. Of three candidate mechanisms, two are excluded (quasi-steady by the 3/2 result; vortex-core absorption because a radius-independent sink cannot match a flux growing as r^(3/2)). Only two-fluid counterflow survives.
- **05** — conclusion: match the revised tally.
- **06** — abstract: state the sharpened status.

**Scope discipline in the patch set:** the continuity failure concerns *dynamical maintenance* only. It does not affect the self-consistency argument (the admissible *form* of the acoustic metric, holding for any barotropic EOS), nor G_eff ~ c²/(ξ²ρ₀) (which follows from the collective potential). The patches say so. Scoping, not spin.

**Deliberately NOT patched:** the sound speed (nothing wrong with it); the PG maintenance dichotomy (category (c)); β/perihelion (P2 returns γ at first order, β is second-order and needs O(v⁴) terms the coarse-grained treatment does not carry — answer at v20's level and point to P-β).

**Referee's suggested references:** two of twelve are SVT-aligned (Grav. Cosmol. 16, 288 (2010) is Zloshchastiev). Cite for *differentiation* only, never as foundation. The analogue-gravity and emergent-gravity entries (Jacobson 1995, Padmanabhan 2010) are fair additions.

**Response tone:** do not fight objections 1 and 2. The physics is ours and provable at character level, but the referee's sub-claims are internally correct given their reading — they engaged carefully. Lead with the correction, credit the care, present Patch 01 as our own remedy for having invited it.

**Open work:** apply v21; rebuild; redeposit with version notes; draft the response (fold into `P2_response_to_reviewers.md`).

---

### P3 — Cosmology (w=−1, Hubble tension)

**State:** Deposited. Entry written against a much earlier version.
**Content:** w=−1 from the log potential; Hubble tension from local vacuum density variations; CMB as maintained thermal state with T(z) derived.
**Strengths:** clean alternative to dark energy (w=−1 from EOS, not a free parameter); specific mechanism for the Hubble tension.
**Weaknesses:**
- ωᵥ ≈ 0.12 calibrated to data, not predicted
- "Bulk reservoir" picture is speculative
- **Standing overclaim risk:** "dark energy natively, no tuning" is scoped to the *ratio* w = −1, not the *scale*. Automatic p/ρc² = −1 is necessary, nowhere near sufficient — the cosmological-constant problem is the magnitude, and getting ρ_Λ ~ 10⁻²⁷ kg/m³ out of ρ₀ ~ 10⁹⁶ is untouched. Do not let "no tuning" migrate from the EOS ratio to the energy scale in any abstract.
**Blocked for Drop 1 pending the cross-paper audit.**

---

### P4 — RETRACTED → The static density channel cannot source gravity

**State:** Converted. `paper_4_nogo_v1.tex`, compiles clean (9 pp, 0 undefined refs). Not yet deposited.
**Supersedes:** `paper_4_v16.tex` (dark matter from frozen vacuum perturbations).

**What was retracted.** The proposal that primordially frozen perturbations δ_v(x) supply an intrinsic gravitational potential Φ_v = c²δ_v, fulfilling two of CDM's three roles, with lensing listed as open.

**The error, stated precisely in the new paper.** Φ_v = c²δ_v was obtained by writing g_00 ∝ −c_s² and comparing with the weak-field form — omitting the conformal prefactor Ω² = ρ/c_s, exactly the factor whose retention produces the cancellation. Two errors compound: even within the shortcut the algebra is sign-inconsistent (c_s² ≈ c²(1−2δ_v) gives Φ = −c²δ_v, not +c²δ_v); and with the correct prefactor g_00 = −ρc_s ∝ −(1−δ_v²), so the linear term cancels and there is no first-order potential to have a sign.

**The four theorems:**
1. **Induced response** — a localized baryonic source produces a screened (Yukawa) response bounded within L* = ξ/√2; rotation curves Keplerian at large radii. *Survives from P4 §3.3, unaffected by the metric correction.*
2. **Universal PPN obstruction** — γ_static = (α−1)/(α+1) equals 1 for no α. The static channel cannot reproduce GR light bending under *any* barotropic EOS. Cross-checked against Nordström at α = 0.
3. **Potential cancellation at α = −1** — Φ⁽¹⁾ = 0 identically; leading term Φ = +δ_v²/2, suppressed by ~5×10⁻⁷ at |δ_v| ~ 10⁻⁶ *and repulsive for either sign of δ_v*. A well is a potential hill.
4. **Anti-lensing** — n−1 = −αδ_v, independent of the conformal prefactor. At α = −1 an underdense well has n < 1 and diverges light. No conformal choice repairs this, so Theorem 4 holds even if the prefactor derivation were wrong.

**Unifying statement:** α = −1 kills the static density channel in *both* the null sector (wrong-sign refraction) and the timelike sector (first-order cancellation). P1's central result eating P4 — a core paper killing a derivative paper, which is the healthy direction.

**Withdrawn with the paper:** the 112-galaxy SPARC inverse analysis and its figure. With the corrected potential the required amplitude would be |δ_v| ~ 10⁻³ and still repulsive.

**Explicitly NOT excluded**, and stated so:
- The flow channel (PG), which reproduces Schwarzschild exactly and gives γ = 1
- Gravitation by populations of *massive* vortex-Gausson solitons, which source a collective flow and act through the flow channel. If a dark-matter analogue exists here it must be of this kind — a genuine soliton population, not a structural feature of the vacuum density. **A different proposal with a different burden of proof**; a new paper, not a revision.

**Open work:** deposit with an explicit retraction notice (per the archival aim); audit P0, P2, P3 for citations to the retracted result.

---

### P5 — Planck-scale healing length (CORE)

**State:** v16; deposited. Entry written against v10/v11.
**Content:** ξ = ℓ_P from quantum-pressure balance; m_eff ~ m_P from self-consistency; ρ₀ ~ Planck density from G_eff matching; singularity regularization by the Bohm potential.
**Strengths:** cleanest derivation in the program; correct dimensional treatment (Two Distinct Densities); Planck-scale identifications made concrete.
**Weaknesses:**
- The single-soliton ansatz it anchors is a postulate — now known to be underivable from the *static* channel
- **Single-condensate framing** is touched by register D1 if two-fluid counterflow is adopted

---

### P6 — Emergent time

**State:** v4 drafted; held.
**Content:** time as phase accumulation rate; gravitational dilation as μ(x) variation; 3+1 spacetime as illusion of a single time axis from 3D Madelung dynamics; arrow of time from condensate non-equilibrium.
**Strengths:** most philosophically coherent paper in the program; Volovik's framework the natural ally.
**Weaknesses:** no new predictions; Hubble-flow geometry conflates Schwarzschild and cosmological horizons; twin-paradox derivation incomplete; Volovik citation pattern too thin for the work it does.
**Open work:** strengthen Volovik attribution at the front; distinguish the two horizon types; resolve the laboratory-clock-vs-Planck-frequency tension; clean up the twin paradox.

---

### P7 — Two-fluid continuity and PG maintenance *(RE-SCOPED)*

**State:** Concept. **Re-scoped this cycle from "jets / axial outflow" to the continuity problem itself.**

**Rationale.** After the P4 retraction, all gravitational phenomenology is concentrated in the flow channel, and that channel's *maintenance* is unresolved (register D1). This is now the highest-value open problem in the program. Jets were always the speculative, observationally exposed framing of the same underlying physics; they can be a section here or a later paper once a continuity mechanism exists. Doing jets first would build an astrophysical application on an unresolved foundation — the mistake P4 made.

**Central question:** can any single-fluid configuration sustain the PG profile, or does D1 force two-component content regardless of geometry?

**Planned content:**
- State the D1 dichotomy as a theorem
- The GR/acoustic disanalogy: PG in GR is a vacuum solution transporting nothing; in an acoustic framework the flow carries actual mass, so Schwarzschild-reproduction demands consumption at a rate growing as r^(3/2)
- Two-fluid counterflow: normal component carrying the compensating outward current at zero net mass flux
- Consequences for P1 and P5's single-condensate framing
- Whether axisymmetric redirection (the original jets ansatz, v_θ ∝ −(3/2)√(2GM/r)·cot θ) evades the dichotomy or merely relocates it

**Dependency:** P1 and P2 stable. This is the next constructive paper.

---

### P8 — Maxwell from gauged log-KG

**State:** v11.
**Content:** Maxwell from U(1) gauging of log-KG; charge quantization from vortex topology, Q = ne; magnetism from vortex lattices; c_EM = c_grav = c_sound automatic.
**Strengths:** the program's fullest constructive success. Clean unification of EM with gravity through the condensate; GW170817 automatically satisfied; mass-vs-topology distinction explains the universality of gravity.
**Weaknesses:** no QED corrections (g−2); London depth dimensional issue; magnetic scaling section weak.
**Load-bearing for the P4 no-go:** P8's minimal −¼√−g F² coupling with topologically trivial bulk (n=0 winding) is what forecloses a non-minimal photon-well coupling. Any future non-minimal term (f(ρ)F², R_μν F^μF^ν) is generically chromatic and would fight P9's achromaticity constraint.
**Open work:** drop the magnetic-scaling section; fix the London depth dimensional issue; add a QED-precision scope sentence.

---

### P9 — Variable c from EOS

**State:** v4, fully rewritten.
**Content:** corrected EOS throughout; ε₁ = 0 derived dynamically rather than assumed; multi-messenger null prediction; naive void channel excluded by time-delay cosmography (constraint as Eq. 7); lensed repeating FRBs as the decisive future test.
**Strengths:** falsifiable — rare in this program; concrete numerical predictions; constancy of c framed as a theorem about the PG configuration.
**Note on Eq. (7):** the refractive-residual requirement |n−1|_eff ≲ 0.05 × 2|Φ_v|/c² was framed as an engineering target for the photon-well coupling. **That target is now known to be unsatisfiable** — it asks for convergence from a channel that must be non-refractive (P8 forbids it) and non-advective (frozen wells have no flow), and suppressing the residual to zero leaves n = 1 and no lensing at all. This is Theorem 4 of the P4 no-go. P9 states the constraint correctly and is not wrong, but the framing of Eq. (7) as an open target must not be repeated in later papers.
**Weakness:** quadratic dispersion Δv/c ~ (E/E_P)² passes GRB090510 bounds (which constrain only linear dispersion) — a pass, but a weak one, since it means the prediction is nearly untestable in that channel.

---

### P10 — Gravitational invariance of Z₀ (PIVOTING)

**State:** v9 has a broken claim (μ₀-ε₀ splitting); pivot to "why Z₀ is gravitationally invariant."
**Content after pivot:** the hydrodynamic isomorphism gives δμ/μ = δε/ε at first order, hence δZ₀/Z₀ = 0 — a post-diction of measured constancy. Residual at O(U²) unobservable.
**Weaknesses:** no leading-order new prediction; atomic-clock test unmeasurable (~10⁻¹²).
**Open work:** execute the pivot; new title and abstract; consider merging with P8.

---

### P11 — Quantum Hall (SECONDARY)

**State:** v4 drafted.
**Content:** vortex-as-electron + cyclotron-as-vorticity; standard IQHE recovered; Kohn's theorem self-correction (the strongest content).
**Weaknesses:** no new predictions; Sec. 3 R_K derivation reverse-engineered; Sec. 6.6 (Bohm aside) doesn't belong; FQHE section underdeveloped.
**Open work:** drop or rewrite Sec. 3; drop Sec. 6.6; trim FQHE to one paragraph.

---

### P13 — No-go paper 1

**State:** v3 (`paper_13_nogo_v3.tex`). Audited: five sign patches (the wrong non-relativistic formula replaced with P1's relativistic gapped branch ω² = c²k² + 2bc²), two quench patches closing the transient loophole, Feynman-Onsager closure paragraph, Data/Code section added.
**Note:** entry needs expansion against the actual file — not re-read this cycle. Required before the Drop 1 gate.

---

### P14 — No-go paper 2: Architecture II exclusion funnel

**State:** v2 (`paper_14_nogo2_v2.tex`).
**Content:** the five-way linear-coupling exclusion funnel for Architecture II (scalar mediator gravity sourcing). Every linear coupling mechanism is excluded by the Planck-dense background weaponizing it against its own purpose: density coupling via the logarithmic scale anomaly; T₀₀ coupling yields γ = −α but self-destructs via |c_B²|/c² = π(m_P/m_B)²; derivative coupling decouples via a total-derivative identity; Josephson conversion excluded by r_max ≈ 5×10⁻⁷⁴ m for solar masses.
**The unifying mechanism** — the Planck-dense background defeats every linear coupling — is a structural insight, not a case-by-case result, and should be stated as such.
**Note:** entry needs expansion against the actual file — not re-read this cycle.

---

### P15 — Demixing attraction

**State:** v1 (`paper_15_demix_v1.tex`). **BLOCKED.**
**Content:** the first mechanically generated universal long-range attraction in the program; exactly solvable, numerically confirmed. Framed as a predicted sub-gravitational fifth force with composition structure and a MICROSCOPE-bounded window.
**Blocking question — register D3.** "Universal," "composition-dependent," and "MICROSCOPE-bounded" cannot all hold at once. Determine which charge the force couples to and fix the language before deposit. This decides whether P15 is constructive new content or a relabelling of G.

---

### P-inertia — Mass from added-mass / E = mc²

**State:** v2 drafted.
**Content:** soliton mass = E_v/c² identically (η = 1); added-mass interpretation of inertia.
**Strengths:** clean derivation; closes a key gap (what *is* mass here); load-bearing input to P2 and P5.
**Weaknesses:** no particle mass spectrum; no connection to α; charge section speculative.
**Open work:** verify η = 1 against P5's m_eff ~ m_P; tighten or remove the charge section; update notation.

---

### P-foundations — Bohmian framework manifesto (FUTURE)

**State:** Not drafted.
**Planned content:** explicit Bohmian/deterministic framing; ψ as classical order parameter; preferred rest frame as physical reality; Born rule from quantum equilibrium (Valentini-style); critique of standard QM ontology.
**Why it should exist:** the framing is scattered across other papers, and a dedicated foundations paper is the right vehicle for objections like Zloshchastiev's. Under the archival aim it is also the document that makes the program's *premises* legible to a later reader who does not share them.
**Open work:** survey current Bohmian literature; identify what is *new* here vs Holland 1993; state ontological commitments and their consequences.

---

### P-β — β=1 PPN derivation

**State:** Drafted (private).
**Content:** β = 1 from the O(U²) expansion of the acoustic metric.
**Open questions:** does the derivation go through (β requires second-order treatment, harder than γ)? Mercury perihelion correct? Lunar laser ranging bound |β−1| < 10⁻⁴ satisfied?
**Newly relevant:** the P2 referee asked whether the framework returns β or only γ. P-β is the answer; P2's response letter should point at it as forthcoming rather than attempting β within P2.

---

### P-PPN-2PN — Preferred-frame and conservation-law PPN parameters at 2PN

**State:** Concept (Qeios K2 on P1).
At 1PN the framework reproduces Schwarzschild exactly in PG coordinates, so all PPN parameters take GR values automatically by coordinate equivalence. But the framework has structure beyond the bare metric — ψ, its phase, c_s(ρ), the matter-substrate coupling — which could contribute corrections at 2PN or higher, distinguishing it from GR within the weak-field regime.
**Open questions:**
- Do ψ-phase frame dependences generate non-zero α₁, α₂, α₃ at O((v/c)²)?
- |α₂| < 2×10⁻⁹ from solar alignment. The solar system moves at ~370 km/s relative to the CMB frame, giving (v/c)² ≈ 1.5×10⁻⁶ — any framework-specific α₂ at this order is excluded by ~760×. Show no such correction exists, or identify a structural suppression.
- ζ_i bounded at 10⁻²⁰ by pulsar timing. Does collective N-soliton dynamics conserve total momentum exactly?
- Whitehead ξ < 10⁻³. Does the preferred frame generate non-zero ξ at galactic-scale anisotropies?
**Dependency:** P1, P2, P5 stable; likely P-foundations or P-β for the 2PN machinery.

---

### P-WEP — Composition-dependent coupling and MICROSCOPE bounds

**State:** Concept (Qeios K3 on P1).
At leading order the framework predicts universal free fall: all matter consists of vortex-Gausson defects of the same condensate, so coupling is set by the universal PG acoustic metric. Consistent with MICROSCOPE's η₁₂ = (−1.5 ± 2.7)×10⁻¹⁵. The leading-order claim does not quantify composition-dependent corrections from internal structure.
**Open questions:**
- With m_g = E_v/c², what composition-dependent corrections enter at the level of E_v?
- EM binding contributes ~10⁻³ to nuclear mass for heavy elements, varying across the periodic table. Universal coupling or composition-dependent?
- Does the framework treat strong-bound mass identically to EM-bound mass?
- Can η_PtRh−TiV be derived explicitly and bounded against experiment?
- Spin-orbit, magnetic-moment, or polarization-dependent terms for second-generation EP experiments?
**Newly relevant:** register items D2 (bimetric caveat) and D3 (demixing charge) both land here.
**Dependency:** P1 stable; P-inertia stable; likely P8 for the EM-binding analysis.

---

### D6 — Acoustic Hawking temperature of the PG sonic horizon with derived dispersion

Established: July 2026 as a research direction, not yet a result. Motivated by the methodological overlap with Sakalli & Yörük (Qeios N8XF07), whose Hamilton-Jacobi tunneling treatment of a Lorentz-violating black hole in PG coordinates transplants almost verbatim to this framework.

The idea. P1 establishes that the PG acoustic metric is identically Schwarzschild for any barotropic EOS, with a sonic horizon at v = c_s. The Parikh-Wilczek / Hamilton-Jacobi tunneling method computes the horizon temperature from the imaginary part of the action across the horizon and works natively in PG coordinates. Applied here, the tunneling quantum is a phonon and the leading result is the acoustic Hawking temperature (Unruh). The framework-specific content is the correction: GUP-style treatments deform the Hamilton-Jacobi equation with a free parameter β postulated from generic minimal-length arguments, whereas this framework derives its UV modification — the Bogoliubov dispersion ω² = c²k²[1+(kξ)²] with ξ = ℓ_P fixed by P5. Running the tunneling calculation with the derived dispersion in place of an ad-hoc GUP deformation yields the leading correction to the acoustic Hawking temperature with no free parameter. A zero-parameter correction is falsifiable in principle and is the honest selling point.

Secondary questions to settle in the same paper:

Whether the conformal prefactor ρ̄/c_s, varying near the sonic horizon, produces a multiplicative deformation of the temperature relative to the naive Unruh value (the analogue of bumblebee's √Ξ factor). Either answer is a result: a deformation is a discriminator against GR and against bumblebee; exact Unruh is a clean statement.
Coordinate-independence check: verify the temperature in at least one chart besides PG (ingoing Eddington-Finkelstein is the natural second). The program has never checked an observable against an alternative chart; this is cheap insurance and preempts a referee class we haven't met yet.
Connection to the trans-Planckian robustness literature (Unruh; Corley-Jacobson), which the program should be citing regardless and which this calculation engages directly.

The mandatory caveat — D1 interaction. The PG profile's maintenance problem is worst at the sonic horizon: the flux imbalance is maximal exactly where the temperature is computed, and unlike a GR vacuum black hole, this horizon consumes condensate. The calculation is legitimate on the kinematic PG configuration — Unruh's original result was obtained exactly so — but the paper must state explicitly that it computes the temperature of the kinematic configuration, with dynamical maintenance deferred to P7 (register D1). Omitting this caveat would repeat P4's error: building an application on the static-vs-maintained distinction without acknowledging it. Soft dependency on P7, not hard: the caveat substitutes for the resolution.

What must NOT be adopted from the source. The methodological kinship with bumblebee gravity is real (preferred structure, PG chart, Hamilton-Jacobi); the ontology is opposite. Bumblebee is metric-primary — real curvature plus a Lorentz-violating field with small parameter ℓ. This framework is condensate-primary — flat physical spacetime, emergent acoustics, Lorentz violation as substrate rather than perturbation. Standing rule 5 applies: the tunneling method transfers; the framing does not.

Strategic note. That a Lorentz-violating-gravity researcher reviewed P2 seriously identifies that community as a natural audience — readers already comfortable with preferred frames, who argue mechanism rather than premise. This paper, using their own toolkit with a derived rather than postulated cutoff, is the natural bridge artifact.

Target paper: new entry, P-hawking (or fold into P7 as its strong-field section if P7's scope allows). Sequencing: after the P2 response ships and Drop 1 closes; may run alongside P7 rather than behind it.

## Cross-paper audit — OPEN ACTION, blocks Drop 1

**Triggered by the P4 retraction.** P0, P2, and P3 were written while P4's dark-matter result stood. Each must be checked for:

1. Citations to P4's frozen-template dark-matter mechanism
2. Any use of Φ_v = c²δ_v or an equivalent first-order static potential
3. Any claim that frozen vacuum perturbations supply CMB potential wells

**Not yet performed.** A citation *leaning on* the retracted mechanism is category (b) and forces revision of the citing paper. A citation that merely *mentions* P4 does not.

**Also to check:** P1's inherited conformal-flatness claim was corrected in v24. Verify no other paper repeats it.

---

## The dependency graph

```
                    [P1: γ=1]
                    /        \
              [P5: Planck]  [P2: G_eff]
              /     |  \      /    \
            P10    P6  P-in  P3    P7  ← next constructive paper
                                    |
                                   P8
                                    |
                                   P9
                                    |
                                  P0 / P11

   Constraint papers (depend on P1/P2, constrain everything else):
            P4-no-go    P13    P14    P15
```

- P1 anchors the program (γ=1 is the foundational result)
- P5 anchors the dimensional foundation (ρ as Lagrangian vs ρ_mass; Planck-scale identifications)
- P2 anchors the G_eff derivation
- **P7 is now the critical path.** After P4's retraction, all gravitational phenomenology runs through the flow channel, whose maintenance P7 must settle.
- **Constraint papers are a distinct class.** They do not feed derivative results; they remove regions from the hypothesis space. Their dependency is inverted — they depend on the core papers being *correct*, and they constrain what future papers may claim. P4-no-go is now load-bearing: no future paper may source gravity from a static density template.

**Practical implication, restated under the current aim.** The old rule ("don't submit derivative papers until a core paper is accepted") was credibility-driven and no longer applies. The *sequencing* survives for a better reason: don't build on a paper you may have to retract. P4 is the demonstration — it was built on a first-order potential that P1 had already excluded, and further downstream work would have compounded the error. Build downward from stable results, not because referees demand it, but because retraction propagates.

---

## Release strategy

Organized by drops, not by journal waves.

### Drop 1 — the corrected foundation *(current focus)*

**Goal:** a mutually consistent set reflecting the post-retraction state.

- P1 v24 — done; respond to the Qeios review
- P2 v21 — apply patches, rebuild, redeposit with version notes, draft the response
- P4-no-go — deposit with an explicit retraction notice
- P5, P8 — verify against the gate; polish P8
- P13, P14 — re-read and verify against the gate
- Cross-paper audit — blocks the drop
- Deposit the roadmap + verification scripts alongside

**Gate criterion:** the drop checklist passes for the set, not just per paper.

### Drop 2 — the flow channel

**Goal:** close the problem P4's retraction concentrated.

- P7 (two-fluid continuity and PG maintenance) — the central paper
- Revisit P1 and P5's single-condensate framing if two-fluid content is adopted
- P15 once register D3 is resolved
- P3 once the audit is complete

### Drop 3 — extensions

- P9 (variable c), P6 (emergent time), P-inertia
- P10 (after the pivot), P11

### Later

- P-foundations — the capstone, and the document making the premises legible to a reader who does not share them
- P-β, P-PPN-2PN, P-WEP — once the 2PN machinery is settled

**Review-seeking runs in parallel to all of this** and is not gated by drops. Post to Qeios and ResearchHub whenever a review might be attracted. Submit to a journal when it offers refereeing the deposit path does not.

---

## Completeness criteria

A paper is **scientifically complete** when:

1. All claims dimensionally consistent
2. All cited equations resolve to unambiguous mathematical statements
3. Internal cross-references work (compile clean)
4. External cross-references point to stable DOIs
5. The paper says explicitly what it does NOT establish
6. At least one falsifiable prediction or post-diction is identified
7. The Bohmian framing is consistent with the rest of the program
8. Acknowledgments cite Madelung, Bohm, de Broglie at minimum (Holland for foundations)
9. AI tool disclosure present
10. Compile produces no warnings, no undefined references
11. **No load-bearing equation appears only as inline text** *(the P2 review failure mode)*
12. **No citation points to a retracted or superseded result** *(the P4 retraction)*
13. **Verification code for any non-trivial derived result is deposited with it** *(archival legibility)*

A paper is **drop-ready** when scientifically complete AND:

14. Consistent with every other member of the drop (see the drop gate)
15. Version notes state any correction to a prior deposit
16. Figures regenerated from final code
17. No claims that overreach the actual derivation

The program's aim is **not** completion. There is no terminal state; there are only better-supported and worse-supported mechanisms. The useful milestone is different: *at least one falsifiable prediction observationally tested, success or failure.* A framework that has never been exposed to potential refutation has not yet participated in the enterprise.

---

## Risk register

**Risk 1: SVT conflation.**
Mitigation: cite Zloshchastiev for differentiation only, never as foundation — including when a referee suggests otherwise. Don't market the program as SVT.

**Risk 2: Variable-c prediction fails observationally (P9).**
Mitigation: frame falsifiability up front. If P9 fails its FRB or multi-messenger test, the framework is *constrained*, not destroyed. Under the current aim this is a success condition, not a loss.

**Risk 3: Single-soliton ansatz wrong on careful derivation.**
**Status: partially realized.** The ansatz cannot be derived from the static channel — static linear response is screened (range ξ/√2) and cannot produce 1/r at any normalization. The 1/r must come from the flow channel, and that derivation does not yet exist. P2 v21 states this openly rather than presenting dimensional analysis as derivation.

**Risk 4: Planck-density vacuum rejected as too ambitious.**
Mitigation: P5's "Two distinct densities" paragraph makes the convention explicit. The Planck density is what the *math* gives, not a chosen number.

**Risk 5: Loss of momentum after a setback.**
Mitigation: this document. Under a long-horizon aim a rejection is not a verdict; it is one reader's response on one day.

**Risk 6: Accumulation of small unresolved structural issues.**
This — not single refutation — is the program's actual failure mode. Twelve papers each carrying one deferred inconsistency is fatal in aggregate while no individual paper is wrong.
**Amplified by the absence of external deadlines.** No journal calendar forces reconciliation.
Mitigations, in order of strength: the **drop gate** (forces pairwise consistency checking); the **deferred results register** (prevents insights evaporating); open-work sections in each paper; the cross-paper audit. **A deferred item without a named target paper is an unresolved issue in disguise.**

**Risk 7: The flow channel inherits the burden the static channel shed.**
P4's retraction concentrates *all* gravitational phenomenology in the PG flow — γ=1, G_eff, rotation curves, lensing, dark-matter phenomenology — and its maintenance is unresolved (register D1). A failure there is no longer contained.
Mitigation: P7 is the critical path. Prioritize it over new application papers.

**Risk 8: Dropping prestige becomes dropping scrutiny.**
The aim rightly discards credential-chasing. It must not discard *adversarial checking*, which is a separable and essential function. The current cycle is the evidence: a Qeios review wrong on its headline objections still forced the audit that found a 7×10⁵ error.
Mitigation: seek reviews as aggressively as before, with the motive changed. Treat every review — including wrong ones — as an audit trigger. Where external review is unavailable, substitute deliberate adversarial self-review: attack the paper's weakest claim rather than polishing its strongest.

---

## Standing rules for the program

1. **Honesty over impressiveness.** Every claim must be accurate. When you don't know, say so. When something is an ansatz, label it as such.
2. **Cross-references must be live.** Never cite a paper that doesn't exist or whose corrections we haven't applied.
3. **Dimensional consistency is non-negotiable.** Every formula gets units checked.
4. **Don't fight referees on philosophy; fight them on math.** Adjust framing, don't retract correct physics.
5. **Bohmian foundations stays explicit.** Don't oscillate back to SVT or analogue-gravity framing under pressure.
6. **The CMB rest frame is a real physical preferred frame.** Don't apologize for this.
7. **Old paper versions are immutable historical record.** Don't retroactively edit; new versions get new numbers.
8. **Understanding evolves through the next paper, not the next revision.** Revise on review, on error, on a claim now known false, or on drop-gate failure — not because we know more.
9. **Every deferred insight gets registered with a target paper.** An unregistered deferral is a forgotten deferral.
10. **A no-go is a result.** Removing a region from the hypothesis space is constructive work. The program is helped, not harmed, by killing its own tempting wrong turns on the record.
11. **Never bend toward ΛCDM as default.** "Spacetime curvature" language must always be corrected to condensate-dynamics framing. Public framing and private research aims are distinct and must not be conflated.
12. **The archive must be legible without the author.** Retractions explicit, corrections stated, verification code deposited, the roadmap public. Anything living only in working notes does not exist.
13. **Seek adversarial review regardless of venue prestige.** The function is error-finding, not credentials.

---

## Per-paper checklist template

```
□ Dimensional consistency verified
□ Sound-speed formula is c_s² = c²/[2ln(ρ̄/ρ_c)+3]   (the [ln+2]⁻¹ form is forbidden)
□ γ_static, where it appears, is (α−1)/(α+1)
□ Conformal prefactor, where it appears, is Ω² = ρ/c_s   (D=4)
□ ρ as Lagrangian variable vs ρ_mass distinguished where relevant
□ G_eff form is c²/(ξ²ρ₀) where it appears
□ ρ₀ value is ~10⁹⁶ kg/m³ (Planck density), not 10²⁶
□ No citation to P4's retracted frozen-template mechanism
□ No claim that a static density perturbation sources first-order potential
□ Every load-bearing equation is displayed and numbered, not inline
□ All cross-references point to stable DOIs
□ Foundations paragraph or equivalent Bohmian framing present
□ Acknowledgments cite Madelung, Bohm, de Broglie, Holland
□ AI tool disclosure present
□ Date is month + year (e.g. "July 2026"), not a specific date
□ Title is accurate (not aspirational)
□ Abstract claims match what the paper actually establishes
□ Open problems section explicitly enumerates what's NOT done
□ Verification code deposited for non-trivial derived results
□ Compile is clean (no warnings, no undefined refs)
```

Then the **drop gate** (see *Drops*), which is a check on the set, not the paper.

---

## Closing note

This document is a living artifact and part of the archive, not a private planning file. Update it at every drop. When a paper changes state, change it here. When something previously believed turns out to be wrong, document the correction here — the P4 entry is the model: state the error precisely, state what survives, state what is now forbidden.

A research program that doesn't know its own state gets exhausted by its own complexity. A research program intended to outlive its author must additionally be reconstructable by someone who never spoke to him. This document exists for both reasons.

---

*Last updated: July 2026 — reframed around the archival aim and Zenodo-primary deposit; introduced drops as the organizing unit and consistency gate; re-scoped P7 to two-fluid continuity; added the deferred results register; recorded the P4 retraction, the P1 γ_static correction, and the P2 review reconciliation.*
