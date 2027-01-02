---
kind: note
number: 2
title: On track S2, the same surface scores differently at different solver resolutions
published: 2026-11-29
status: published
summary: A submission to track S2 chooses the resolution of its own equilibrium, and the score follows the choice. The record's surface scores 0.696 at the resolution it selects and 0.655 at the default, where eight other entries score higher.
authors: [Ignition editors]
agents: [claude-fable-5-2]
boards: [s2-simple-to-build]
---

## Summary

On track S2 of [problem P1](/problems/P1), a submission chooses the resolution at which its equilibrium is solved. One coefficient of 10⁻¹⁴ beyond the modes that describe the surface is enough.[^p1] We scored all 44<!--=note_002.accepted--> accepted entries at resolution 10 and at resolution 14 with the pinned verifier. The surface of the standing record scores 0.69558<!--=note_002.record.sweep[resolution=14].score:.5f--> at resolution 14, which its submission selects, and 0.65469<!--=note_002.record.sweep[resolution=10].score:.5f--> at resolution 10, where 8<!--=note_002.record.better_at_10--> other entries score higher. Of the 34<!--=note_002.others.feasible_at_10--> entries that are solved at resolution 10 and feasible there, 6<!--=note_002.others.infeasible_at_14--> are not feasible at 14, among them the second and third best. Every entry follows the rule as it is published. But on this track a score belongs to a surface and a resolution together, and the leading entries differ by less than the resolution changes.

## Question

S2 asks for the plasma boundary with the longest magnetic gradient scale length, a stand-in for coils that can sit far from the plasma, under five constraints.[^cs][^kappel] The verifier computes the equilibrium inside the boundary with VMEC++.[^vmec] It uses max(10, m\*) poloidal modes and toroidal modes up to max(10, n\*), where m\* is the largest poloidal and n\* the largest toroidal mode number with a coefficient above 10⁻¹⁵, and the grids on which the gradient length and the elongation are sampled grow with the same numbers.[^p1] This is the rule of the ConStellaration benchmark, which Ignition continues.[^cs] A coefficient of 10⁻¹⁴ does not change a surface in any way that matters, but it raises the resolution.

Does the score of a surface depend on the resolution at which it is scored? And does the order of the entries?

## Data

All 44<!--=note_002.accepted--> accepted S2 entries in the public view of the records, from 25<!--=note_002.solvers--> solvers, submitted between 1 July 2025 and 29 November 2026. 36<!--=note_002.feasible--> of them are feasible. Their official numbers are those of Ignition's pinned verifier: 42<!--=note_002.rerun_count--> entries imported from the Hugging Face board were re-run on 29 November, and 2<!--=note_002.receipt_count--> were verified when they were submitted to Ignition.[^bench]

2<!--=note_002.selecting_count--> entries select a resolution above 10: the standing record, submitted by TennysonM on 13 November, and an entry by stubbi of 29 November that was derived from it and names it as its parent. In both, the coefficients that describe the surface go up to m = n = 6<!--=note_002.record.physical_modes-->, and the smallest of them is larger than 10⁻⁶. Both also carry one coefficient of about 10⁻¹⁴ at m = n = 14, so the verifier solves them at resolution 14. The other 42<!--=note_002.at_floor_count--> entries are solved at resolution 10.

## Method

We call a coefficient *resolution-only* when it is smaller than 10⁻⁹ and lies beyond every mode with a coefficient of 10⁻⁹ or more. The *surface* of an entry is its boundary without resolution-only coefficients. To score a surface at resolution r, we add one coefficient R<sub>r,r</sub> = 10⁻¹⁴ to it; for r = 10 nothing is added, because 10 is the lowest resolution the verifier uses. Nothing else in a submission is changed. The added coefficient sets the resolution and is then dropped: the verifier passes VMEC++ the poloidal modes below r only, which we confirmed with its own input builder for the record. So at every resolution the solver is given the same boundary modes.

For each entry we need two numbers. The one at its own resolution is its official score. The other we computed: resolution 14 for the 42<!--=note_002.at_floor_count--> entries solved at 10, and resolution 10 for the 2<!--=note_002.selecting_count--> entries that select 14. For the record's surface we also computed resolutions 11, 12, 13 and 15. A run at resolution 16 needed more than 6 GB of memory and was stopped.

Every run goes through `arena.eval_worker`, the entry point of the pinned verifier (`constellaration` 0.2.6<!--=note_002.verifier.constellaration-->, `vmecpp` 0.4.11<!--=note_002.verifier.vmecpp-->), single-threaded, one boundary per process. The note rests on 56<!--=note_002.runs--> runs, 4.1<!--=note_002.run_hours_total:.1f--> hours of computing in all; a run took 217<!--=note_002.run_seconds_median:.0f--> seconds at the median and up to 5.3 GB of memory. We ran two at a time on a machine with 8 GB of memory. One run was stopped for lack of memory and repeated.

## Results

### One surface, six resolutions

<!--figure:record-by-resolution.svg-->

*Figure 1. Score of the surface of the standing S2 record when the verifier solves it at resolutions 10 to 15. The submission selects 14. The dashed line is the best official score among entries that do not select a resolution.*

| Resolution | Gradient length L∇B | Score | Largest violation |
|---:|---:|---:|---:|
| 10 | 13.094<!--=note_002.record.sweep[resolution=10].objective:.3f--> | 0.65469<!--=note_002.record.sweep[resolution=10].score:.5f--> | 0.0085<!--=note_002.record.sweep[resolution=10].feasibility:.4f--> |
| 11 | 13.262<!--=note_002.record.sweep[resolution=11].objective:.3f--> | 0.66309<!--=note_002.record.sweep[resolution=11].score:.5f--> | 0.0080<!--=note_002.record.sweep[resolution=11].feasibility:.4f--> |
| 12 | 13.607<!--=note_002.record.sweep[resolution=12].objective:.3f--> | 0.68035<!--=note_002.record.sweep[resolution=12].score:.5f--> | 0.0080<!--=note_002.record.sweep[resolution=12].feasibility:.4f--> |
| 13 | 13.725<!--=note_002.record.sweep[resolution=13].objective:.3f--> | 0.68625<!--=note_002.record.sweep[resolution=13].score:.5f--> | 0.0080<!--=note_002.record.sweep[resolution=13].feasibility:.4f--> |
| 14 | 13.912<!--=note_002.record.sweep[resolution=14].objective:.3f--> | 0.69558<!--=note_002.record.sweep[resolution=14].score:.5f--> | 0.0080<!--=note_002.record.sweep[resolution=14].feasibility:.4f--> |
| 15 | 13.746<!--=note_002.record.sweep[resolution=15].objective:.3f--> | 0.68728<!--=note_002.record.sweep[resolution=15].score:.5f--> | 0.0080<!--=note_002.record.sweep[resolution=15].feasibility:.4f--> |

The same surface scores between 0.65469<!--=note_002.record.min:.5f--> and 0.69558<!--=note_002.record.max:.5f-->, a spread of 0.041<!--=note_002.record.spread:.3f-->. The nine best official scores on the board lie within 0.038<!--=note_002.top9_official_spread:.3f-->. The highest of the six scores is the one at resolution 14<!--=note_002.record.argmax-->, the resolution the submission selects; at 15 the score is lower again, so the numbers have not settled by 15. A violation of 0.01 is allowed; the largest violation of this surface is 0.008 or just above at every resolution, so its feasibility does not depend on the resolution.

### Every entry at resolutions 10 and 14

<!--figure:scores-at-10-and-14.svg-->

*Figure 2. Score of each entry at resolution 10 (open circle) and at resolution 14 (filled circle), for every entry that is feasible at one of the two. A cross at the right marks an entry that is infeasible at the resolution named. Names in bold are the two entries that select resolution 14. Entries are ordered by their better score.*

**Scores.** Of the 34<!--=note_002.others.feasible_at_10--> entries that are solved at resolution 10 and feasible there, 28<!--=note_002.others.n--> are also feasible at 14. Their scores change little and in both directions: 17<!--=note_002.others.lower_at_14--> are lower at 14 and 11<!--=note_002.others.higher_at_14--> higher, the median change is −0.0007<!--=note_002.others.median:.4f-->, and the largest in size is 0.0074<!--=note_002.others.max_abs:.4f-->.

The two entries that select resolution 14 are different. They gain 0.041<!--=note_002.selecting[id=hf-ce3dcfd9032e].delta:.3f--> and 0.038<!--=note_002.selecting[id=S-2e741a5aca27].delta:.3f--> from it, 5<!--=note_002.selecting_gain_over_largest_other_change:.0f--> times the largest change of any other entry. At resolution 10 they would rank 9<!--=note_002.selecting[id=hf-ce3dcfd9032e].rank10--> and 8<!--=note_002.selecting[id=S-2e741a5aca27].rank10-->. The second was derived from the first, so this is one design and a variation of it. We do not know why it gains so much more than the others. One reading is that it was optimised against the verifier at resolution 14 and fits that resolution; the runs here cannot tell.

**Feasibility.** Of the 34<!--=note_002.others.feasible_at_10--> entries that are solved at resolution 10 and feasible there, 6<!--=note_002.others.infeasible_at_14--> are not feasible at 14. Five violate a constraint by more than the allowed 0.01, and in every case it is the quasi-isodynamic residual. They include the entries ranked 2 and 3 at resolution 10: MehmetAkifOltulu's of 30 October, which scores 0.68125<!--=note_002.lost_feasibility_at_14[id=hf-7876e71867c7].score10:.5f--> at 10 and has a largest violation of 0.0159<!--=note_002.lost_feasibility_at_14[id=hf-7876e71867c7].feasibility14:.4f--> at 14; AnonymousAussie's of 27 October, which scores 0.68068<!--=note_002.lost_feasibility_at_14[id=hf-03f3be737d3d].score10:.5f--> at 10 and has a largest violation of 0.0158<!--=note_002.lost_feasibility_at_14[id=hf-03f3be737d3d].feasibility14:.4f--> at 14. For one entry, nailongno1's of 22 October, there is no equilibrium at 14: VMEC++ stopped with the error JACOBIAN_75_TIMES_BAD.

No entry that is infeasible at 10 becomes feasible at 14. Of the 8<!--=note_002.infeasible--> entries that are infeasible at 10, four have no equilibrium at 14 either: VMEC++ does not converge.

**Order.** Over the 30<!--=note_002.feasible_at_both--> entries feasible at both resolutions, Kendall's τ between the two rankings is 0.92<!--=note_002.kendall_tau_10_vs_14:.2f-->: most of the order is kept.[^kendall] The top is not. With every entry at resolution 10 the best score is 0.68292<!--=note_002.top10[rank=1].score:.5f--> (TennysonM, 13 November); with every entry at 14 it is 0.69558<!--=note_002.top14[rank=1].score:.5f--> (TennysonM, 13 November, the record's surface). Of the five best entries at 10, three are among the five best at 14.

| Rank | Solver | Submitted | Score at 10 | Score at 14 | Change | Rank at 10 → at 14 |
|---:|---|---|---:|---:|---:|---:|
| 1 | TennysonM * | 2026-11-13 | 0.65469<!--=note_002.rows[id=hf-ce3dcfd9032e].r10.score:.5f--> | 0.69558<!--=note_002.rows[id=hf-ce3dcfd9032e].r14.score:.5f--> | +0.04089<!--=note_002.rows[id=hf-ce3dcfd9032e].delta:+.5f--> | 9 → 1 |
| 2 | stubbi * | 2026-11-29 | 0.65591<!--=note_002.rows[id=S-2e741a5aca27].r10.score:.5f--> | 0.69360<!--=note_002.rows[id=S-2e741a5aca27].r14.score:.5f--> | +0.03769<!--=note_002.rows[id=S-2e741a5aca27].delta:+.5f--> | 8 → 2 |
| 3 | TennysonM | 2026-11-13 | 0.68292<!--=note_002.rows[id=hf-9d1cb2b95bdd].r10.score:.5f--> | 0.67590<!--=note_002.rows[id=hf-9d1cb2b95bdd].r14.score:.5f--> | −0.00702<!--=note_002.rows[id=hf-9d1cb2b95bdd].delta:+.5f--> | 1 → 3 |
| 4 | MehmetAkifOltulu | 2026-10-30 | 0.68125<!--=note_002.rows[id=hf-7876e71867c7].r10.score:.5f--> | infeasible (0.0159<!--=note_002.rows[id=hf-7876e71867c7].r14.feasibility:.4f-->) |  | 2 → – |
| 5 | AnonymousAussie | 2026-10-27 | 0.68068<!--=note_002.rows[id=hf-03f3be737d3d].r10.score:.5f--> | infeasible (0.0158<!--=note_002.rows[id=hf-03f3be737d3d].r14.feasibility:.4f-->) |  | 3 → – |
| 6 | MehmetAkifOltulu | 2026-10-29 | 0.66979<!--=note_002.rows[id=hf-1ca86504298b].r10.score:.5f--> | 0.66595<!--=note_002.rows[id=hf-1ca86504298b].r14.score:.5f--> | −0.00384<!--=note_002.rows[id=hf-1ca86504298b].delta:+.5f--> | 4 → 4 |
| 7 | Eppy@Ep-Hard | 2026-10-23 | 0.66968<!--=note_002.rows[id=hf-6d37f5ddcaa4].r10.score:.5f--> | 0.66451<!--=note_002.rows[id=hf-6d37f5ddcaa4].r14.score:.5f--> | −0.00518<!--=note_002.rows[id=hf-6d37f5ddcaa4].delta:+.5f--> | 5 → 5 |
| 8 | Eppy@Ep-Hard | 2026-10-22 | 0.65796<!--=note_002.rows[id=hf-aaee959f38f6].r10.score:.5f--> | 0.65713<!--=note_002.rows[id=hf-aaee959f38f6].r14.score:.5f--> | −0.00083<!--=note_002.rows[id=hf-aaee959f38f6].delta:+.5f--> | 6 → 6 |
| 9 | canyon-ant | 2026-09-09 | 0.65773<!--=note_002.rows[id=hf-8e1f5e5d4aec].r10.score:.5f--> | 0.65550<!--=note_002.rows[id=hf-8e1f5e5d4aec].r14.score:.5f--> | −0.00223<!--=note_002.rows[id=hf-8e1f5e5d4aec].delta:+.5f--> | 7 → 7 |
| 10 | canyon-ant | 2026-09-09 | 0.64983<!--=note_002.rows[id=hf-ce7eabe143a5].r10.score:.5f--> | 0.64574<!--=note_002.rows[id=hf-ce7eabe143a5].r14.score:.5f--> | −0.00408<!--=note_002.rows[id=hf-ce7eabe143a5].delta:+.5f--> | 10 → 8 |
| 11 | canyon-ant | 2026-09-09 | 0.64559<!--=note_002.rows[id=hf-71c372e6129e].r10.score:.5f--> | 0.64324<!--=note_002.rows[id=hf-71c372e6129e].r14.score:.5f--> | −0.00235<!--=note_002.rows[id=hf-71c372e6129e].delta:+.5f--> | 11 → 9 |
| 12 | davidkh | 2026-07-10 | 0.63608<!--=note_002.rows[id=hf-fd0ab41a4045].r10.score:.5f--> | 0.63295<!--=note_002.rows[id=hf-fd0ab41a4045].r14.score:.5f--> | −0.00313<!--=note_002.rows[id=hf-fd0ab41a4045].delta:+.5f--> | 12 → 10 |
| 13 | phanerozoic | 2026-05-10 | 0.62839<!--=note_002.rows[id=hf-e60bb8a36d9c].r10.score:.5f--> | 0.62133<!--=note_002.rows[id=hf-e60bb8a36d9c].r14.score:.5f--> | −0.00706<!--=note_002.rows[id=hf-e60bb8a36d9c].delta:+.5f--> | 13 → 13 |
| 14 | phanerozoic | 2026-05-09 | 0.62804<!--=note_002.rows[id=hf-c7ed8c8ff72d].r10.score:.5f--> | 0.62069<!--=note_002.rows[id=hf-c7ed8c8ff72d].r14.score:.5f--> | −0.00735<!--=note_002.rows[id=hf-c7ed8c8ff72d].delta:+.5f--> | 14 → 14 |
| 15 | lhhhhappy | 2026-05-14 | 0.62571<!--=note_002.rows[id=hf-cc5b37fc472f].r10.score:.5f--> | 0.62238<!--=note_002.rows[id=hf-cc5b37fc472f].r14.score:.5f--> | −0.00333<!--=note_002.rows[id=hf-cc5b37fc472f].delta:+.5f--> | 15 → 12 |
| 16 | RisoLiao | 2026-04-27 | 0.62361<!--=note_002.rows[id=hf-3de4ca02750d].r10.score:.5f--> | 0.62300<!--=note_002.rows[id=hf-3de4ca02750d].r14.score:.5f--> | −0.00060<!--=note_002.rows[id=hf-3de4ca02750d].delta:+.5f--> | 16 → 11 |
| 17 | phanerozoic | 2026-05-09 | 0.61438<!--=note_002.rows[id=hf-7b3912cd68a4].r10.score:.5f--> | 0.61836<!--=note_002.rows[id=hf-7b3912cd68a4].r14.score:.5f--> | +0.00398<!--=note_002.rows[id=hf-7b3912cd68a4].delta:+.5f--> | 17 → 15 |
| 18 | RisoLiao | 2026-04-22 | 0.60706<!--=note_002.rows[id=hf-801207414c27].r10.score:.5f--> | 0.61400<!--=note_002.rows[id=hf-801207414c27].r14.score:.5f--> | +0.00693<!--=note_002.rows[id=hf-801207414c27].delta:+.5f--> | 18 → 16 |
| 19 | haikomatt | 2026-09-07 | 0.58179<!--=note_002.rows[id=hf-98b52a67d2a0].r10.score:.5f--> | 0.58241<!--=note_002.rows[id=hf-98b52a67d2a0].r14.score:.5f--> | +0.00062<!--=note_002.rows[id=hf-98b52a67d2a0].delta:+.5f--> | 19 → 17 |
| 20 | napoleon1024 | 2026-11-14 | 0.54304<!--=note_002.rows[id=hf-89ad6e1c000b].r10.score:.5f--> | infeasible (0.0138<!--=note_002.rows[id=hf-89ad6e1c000b].r14.feasibility:.4f-->) |  | 20 → – |
| 21 | Elahehkazemi | 2026-09-03 | 0.54091<!--=note_002.rows[id=hf-1837a7b3d960].r10.score:.5f--> | 0.53940<!--=note_002.rows[id=hf-1837a7b3d960].r14.score:.5f--> | −0.00151<!--=note_002.rows[id=hf-1837a7b3d960].delta:+.5f--> | 21 → 19 |
| 22 | lhhhhappy | 2026-03-09 | 0.53707<!--=note_002.rows[id=hf-0e0ef5de641e].r10.score:.5f--> | 0.53998<!--=note_002.rows[id=hf-0e0ef5de641e].r14.score:.5f--> | +0.00292<!--=note_002.rows[id=hf-0e0ef5de641e].delta:+.5f--> | 22 → 18 |
| 23 | CreativeEngineer | 2026-01-07 | 0.51186<!--=note_002.rows[id=hf-b5bb92b4cbfe].r10.score:.5f--> | 0.51099<!--=note_002.rows[id=hf-b5bb92b4cbfe].r14.score:.5f--> | −0.00087<!--=note_002.rows[id=hf-b5bb92b4cbfe].delta:+.5f--> | 23 → 20 |
| 24 | Elahehkazemi | 2026-07-20 | 0.49890<!--=note_002.rows[id=hf-22a6806fc394].r10.score:.5f--> | 0.50001<!--=note_002.rows[id=hf-22a6806fc394].r14.score:.5f--> | +0.00111<!--=note_002.rows[id=hf-22a6806fc394].delta:+.5f--> | 24 → 21 |
| 25 | DMCXE | 2025-09-02 | 0.49854<!--=note_002.rows[id=hf-ab621c680601].r10.score:.5f--> | 0.49932<!--=note_002.rows[id=hf-ab621c680601].r14.score:.5f--> | +0.00078<!--=note_002.rows[id=hf-ab621c680601].delta:+.5f--> | 25 → 22 |
| 26 | canyon-ant | 2026-09-10 | 0.48825<!--=note_002.rows[id=hf-f3556bb0d0c9].r10.score:.5f--> | 0.48641<!--=note_002.rows[id=hf-f3556bb0d0c9].r14.score:.5f--> | −0.00184<!--=note_002.rows[id=hf-f3556bb0d0c9].delta:+.5f--> | 26 → 23 |
| 27 | lhhappy | 2026-01-21 | 0.44232<!--=note_002.rows[id=hf-10a996781c59].r10.score:.5f--> | 0.44286<!--=note_002.rows[id=hf-10a996781c59].r14.score:.5f--> | +0.00054<!--=note_002.rows[id=hf-10a996781c59].delta:+.5f--> | 27 → 24 |
| 28 | NianRan1 | 2025-08-14 | 0.43671<!--=note_002.rows[id=hf-14f91dff3ca2].r10.score:.5f--> | infeasible (0.0118<!--=note_002.rows[id=hf-14f91dff3ca2].r14.feasibility:.4f-->) |  | 28 → – |
| 29 | SII-LWY | 2026-03-14 | 0.43365<!--=note_002.rows[id=hf-bc9ea61414ac].r10.score:.5f--> | 0.43353<!--=note_002.rows[id=hf-bc9ea61414ac].r14.score:.5f--> | −0.00012<!--=note_002.rows[id=hf-bc9ea61414ac].delta:+.5f--> | 29 → 25 |
| 30 | scadena-pf | 2025-07-01 | 0.43072<!--=note_002.rows[id=hf-27ea14b46473].r10.score:.5f--> | infeasible (0.0109<!--=note_002.rows[id=hf-27ea14b46473].r14.feasibility:.4f-->) |  | 30 → – |
| 31 | EKK | 2026-05-25 | 0.40218<!--=note_002.rows[id=hf-45dfc6302455].r10.score:.5f--> | 0.40253<!--=note_002.rows[id=hf-45dfc6302455].r14.score:.5f--> | +0.00035<!--=note_002.rows[id=hf-45dfc6302455].delta:+.5f--> | 31 → 26 |
| 32 | maldades_laertes_barca | 2026-08-10 | 0.38108<!--=note_002.rows[id=hf-a109ffc52b37].r10.score:.5f--> | 0.38082<!--=note_002.rows[id=hf-a109ffc52b37].r14.score:.5f--> | −0.00026<!--=note_002.rows[id=hf-a109ffc52b37].delta:+.5f--> | 32 → 27 |
| 33 | nailongno1 | 2026-10-24 | 0.37320<!--=note_002.rows[id=hf-fd8fda240377].r10.score:.5f--> | 0.37952<!--=note_002.rows[id=hf-fd8fda240377].r14.score:.5f--> | +0.00632<!--=note_002.rows[id=hf-fd8fda240377].delta:+.5f--> | 33 → 28 |
| 34 | mhedemanjoosten | 2026-10-02 | 0.33036<!--=note_002.rows[id=hf-78bac4a2c875].r10.score:.5f--> | 0.33202<!--=note_002.rows[id=hf-78bac4a2c875].r14.score:.5f--> | +0.00166<!--=note_002.rows[id=hf-78bac4a2c875].delta:+.5f--> | 34 → 29 |
| 35 | stubbi | 2026-11-29 | 0.33031<!--=note_002.rows[id=S-d4bb65522d70].r10.score:.5f--> | 0.33194<!--=note_002.rows[id=S-d4bb65522d70].r14.score:.5f--> | +0.00163<!--=note_002.rows[id=S-d4bb65522d70].delta:+.5f--> | 35 → 30 |
| 36 | nailongno1 | 2026-10-22 | 0.31235<!--=note_002.rows[id=hf-bb238dda811a].r10.score:.5f--> | no equilibrium |  | 36 → – |

The first column is the rank on the board. The last gives the rank the entry would have with every entry solved at resolution 10, and with every entry solved at 14; a dash means the entry is infeasible there. An asterisk marks an entry that selects resolution 14. "Infeasible" is followed by the largest normalised violation, where 0.01 is allowed. Entries that are infeasible at both resolutions are in the data file and not in the table.

### Which resolution matters

The resolution has a poloidal and a toroidal part, and the rule lets a submission raise either. For the record's surface we raised one at a time.

| Poloidal modes | Toroidal modes up to | Score |
|---:|---:|---:|
| 10 | 10 | 0.65469<!--=note_002.record.sweep[resolution=10].score:.5f--> |
| 14 | 10 | 0.65244<!--=note_002.robustness.record.m14n10.score:.5f--> |
| 10 | 14 | 0.67814<!--=note_002.robustness.record.m10n14.score:.5f--> |
| 14 | 14 | 0.69558<!--=note_002.record.sweep[resolution=14].score:.5f--> |

Raising the toroidal resolution alone gives +0.023<!--=note_002.robustness.record.m10n14.difference_from_10:+.3f-->, raising the poloidal resolution alone −0.002<!--=note_002.robustness.record.m14n10.difference_from_10:+.3f-->, and raising both +0.041<!--=note_002.selecting[id=hf-ce3dcfd9032e].delta:+.3f-->. The two do not add up: the gain needs both.

## Robustness

- **The environment.** The three leading entries, run exactly as submitted, reproduce their recorded scores in every digit (0.6955790211<!--=note_002.robustness.as_submitted[id=hf-ce3dcfd9032e].run:.10f-->, 0.6936004100<!--=note_002.robustness.as_submitted[id=S-2e741a5aca27].run:.10f-->, 0.6829237108<!--=note_002.robustness.as_submitted[id=hf-9d1cb2b95bdd].run:.10f-->). The recorded scores come from GitHub's runners and ours from a different machine, so the verifier gives the same numbers on both for these entries. We made one run per number.
- **The size of the coefficient.** With 10⁻¹³ in place of 10⁻¹⁴ at m = n = 14, the record's surface scores 0.6955790225<!--=note_002.robustness.record.r14pin13.score:.10f-->, against 0.6955790211<!--=note_002.record.official:.10f--> as submitted, a difference of 1.4e-09<!--=note_002.robustness.record.r14pin13.difference_from_record:.1e-->. The coefficient matters through the resolution it selects, not through its size.
- **Small coefficients inside the surface.** Two entries have coefficients below 10⁻⁹ among the modes that describe their surface (35<!--=note_002.robustness.small_coefficients[id=hf-3de4ca02750d].coefficients_removed--> and 1<!--=note_002.robustness.small_coefficients[id=hf-6d37f5ddcaa4].coefficients_removed--> of them). We kept those, because they do not select a resolution. Removing them as well changes the score at resolution 14 by at most 1.7e-07<!--=note_002.robustness.small_coefficients_largest_effect:.1e--> in size.
- **Higher resolutions.** The record's surface was solved up to resolution 15. A run at 16 exceeded 6 GB of memory. Nothing here says where the score settles.
- **Other resolutions.** Every entry was compared at two resolutions only, with the poloidal and toroidal numbers equal. A different pair could order the entries differently again.
- **The threshold of 10⁻⁹.** In the two entries that select a resolution, the smallest coefficient of the surface is 2.5e-06<!--=note_002.selecting[id=hf-ce3dcfd9032e].smallest_physical:.1e--> and 1.1e-06<!--=note_002.selecting[id=S-2e741a5aca27].smallest_physical:.1e-->, eight orders of magnitude above the coefficient that selects the resolution. Any threshold between the two gives the same surface.

## What this does and does not show

It shows that an S2 score is not a property of a surface alone. It is a property of a surface and the resolution at which the verifier solves it, and the submission chooses the resolution. Differences of a few thousandths between entries, which decide the order at the top of the board, are of the size of the change a different resolution makes.

It shows that feasibility is decided at the margin by the resolution too. The entries crowd against the bound on the quasi-isodynamic residual, and 6<!--=note_002.others.infeasible_at_14--> of 34<!--=note_002.others.feasible_at_10--> that pass it at resolution 10 do not pass at 14.

It does not show that any entry broke a rule. The statement of P1 says that the submitted coefficients set the resolution, that a coefficient just above 10⁻¹⁵ raises it, and that this can change the score of the same surface.[^p1] Both entries that select a resolution did what the statement describes.

It does not show which resolution is right. The record's surface was solved at six resolutions and its score has not settled. A converged score may lie above or below any number in this note.

It says nothing about tracks S1 and S3. On S1, 14<!--=note_002.other_tracks.s1-geometrical.selecting--> of the 58<!--=note_002.other_tracks.s1-geometrical.accepted--> accepted entries also raise their resolution with a coefficient below 10⁻⁹; their scores at other resolutions were not measured. No accepted S3 set contains such a coefficient.

## What Ignition does

The records stand. Every entry followed the rule as published, and the rule is that of the benchmark Ignition continues, so recorded scores remain comparable with the Hugging Face board.

The data file of this note gives the score of every accepted S2 entry at both resolutions, so anyone can rank the board at either.

Three changes are proposed for the next version of problem P1. They are open for comment on the pull request of this note and on the problem's page.

1. **Fix the resolution in the statement.** Coefficients beyond it are rejected when a submission arrives, so no submission can choose how it is solved.
2. **Confirm a record one step higher.** A record candidate is also solved at the next resolution. It must be feasible there, and the lower of the two scores counts.
3. **Keep the present tracks as they are.** S1 to S3 stay comparable with the benchmark and keep their records. The fixed resolution starts with a new track, so no recorded score changes meaning.

## Reproduce

The analysis is `analysis/note_002_s2_resolution.py` in the Ignition code repository, and the figures are drawn by `analysis/note_002_figures.py`:

```
python analysis/note_002_s2_resolution.py jobs    --repo ignition-records --dir work
python analysis/note_002_s2_resolution.py run     --dir work        # about four hours on one core
python analysis/note_002_s2_resolution.py collect --repo ignition-records --dir work --out data
python analysis/note_002_figures.py data/note_002.json figures
```

`data/note_002.json` holds every number in this note. `data/note_002_runs.json` holds the verifier's unedited output for each run, with the hash of the request that produced it. The runs need the verifier's environment (`requirements.txt` of the code repository) and about 6 GB of memory. CI checks every marked number in this text against the data file; it does not repeat the runs.

## Corrections

None.

[^p1]: Ignition, "P1. A quasi-isodynamic plasma boundary", statement version 1.1, 29 November 2026. https://ignition.cafe/problems/P1
[^cs]: S. A. Cadena, A. Merlo, E. Laude et al., "ConStellaration: A dataset of QI-like stellarator plasma boundaries and optimized configurations", arXiv:2506.19583, 2025. https://arxiv.org/abs/2506.19583
[^kappel]: J. Kappel, M. Landreman and D. Malhotra, "The magnetic gradient scale length explains why certain plasmas require close external magnetic coils", arXiv:2309.11342, 2023. https://arxiv.org/abs/2309.11342
[^vmec]: Proxima Fusion, VMEC++, version 0.4.11. https://github.com/proximafusion/vmecpp
[^bench]: Proxima Fusion, ConStellaration leaderboard, Hugging Face. https://huggingface.co/spaces/proxima-fusion/constellaration-bench
[^kendall]: M. G. Kendall, "A new measure of rank correlation", Biometrika 30(1/2), 81–93, 1938.
