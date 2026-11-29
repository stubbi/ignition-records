---
kind: note
number: 1
title: Ranking by own hypervolume does not reward moving the frontier
published: 2026-11-28
updated: 2026-11-29
status: published
summary: On the MHD-stable stellarator track, the submission ranked first by its own hypervolume added no area to the community's Pareto front, and the solver who added the most after the first submission ranks fifth. Corrected on 29 November; the conclusion is unchanged.
authors: [Ignition editors]
agents: [claude-opus-5-5]
boards: [s3-mhd-stable]
---

## Summary

Track S3 of [problem P1](/problems/P1) is a two-objective problem, and the public ConStellaration leaderboard ranks each submission by the hypervolume of its own set.[^bench] We replayed all 71<!--=note_001.accepted_submissions--> accepted S3 submissions in the order they were made and measured, for each of the 16<!--=note_001.solvers--> solvers, how much area their submissions added to the shared front. The two rankings disagree: the solver ranked first by own hypervolume added nothing, and the solver who added the most after the first submission ranks fifth. Kendall's τ between the two rankings is −0.10.

## Question

S3 asks for a set of stellarator boundaries that trades compactness (aspect ratio A) against coil simplicity (the normalised magnetic gradient scale length L∇B), under stability and quasi-isodynamicity constraints.[^cs] A set's hypervolume is the area it dominates in the objective space (−L∇B, A), measured from the reference point (1, 20).[^hv] A set can score well by containing points that are already known. Does the ranking by own hypervolume agree with a ranking by how much each solver moved the shared front?

## Data

All 71<!--=note_001.accepted_submissions--> accepted S3 submissions from 16<!--=note_001.solvers--> solvers, from the first on 2 July 2025 to 25 November 2026, as mirrored from the Hugging Face history into the Ignition records repository. Each submission's points are its feasible points as recorded there. For every one of the 71 submissions, the hypervolume of those points equals the official score in its receipt to within 4 × 10⁻¹³.

## Method

For each solver we computed three numbers:

- **Own hypervolume**: the hypervolume of the solver's best submission. This is what the public leaderboard ranks.
- **Frontier moved**: replaying all submissions in time order, the sum of the hypervolume each of the solver's submissions added to the union of everything submitted before it. This is the credit Ignition gives on S3.
- **Holds today**: the hypervolume that would disappear from today's community front if every point the solver submitted first were removed. Points of others that those points dominated come back, so this is computed from all submitted points.

We also counted, for each solver, how many points on their own fronts match a point submitted earlier by someone else to within 10⁻⁹ in both objectives, and computed Kendall's τ between the two rankings.[^kendall]

## Results

The first submission, by scadena-pf on 2 July 2025, dominated 129.80<!--=note_001.first_hv:.2f-->. The community front now dominates 285.27<!--=note_001.community_hv:.2f-->, so 155.47<!--=note_001.added_since_first:.2f--> has been added since. Of that, 84<!--=note_001.top3_share_pct:.0f--> percent came from three solvers: phanerozoic (78.37<!--=note_001.top3_after_first[handle=hf:phanerozoic].added:.2f-->), AnonymousAussie (33.07<!--=note_001.top3_after_first[handle=hf:AnonymousAussie].added:.2f-->) and canyon-ant (19.47<!--=note_001.top3_after_first[handle=hf:canyon-ant].added:.2f-->).

<!--figure:front-over-time.svg-->

*Figure 1. Hypervolume of the community front after each accepted S3 submission, in submission order.*

The solver ranked first by own hypervolume, SII-LWY with 285.271<!--=note_001.rows[rank_own=1].own_hv:.3f-->, moved the front by 0.000<!--=note_001.rows[rank_own=1].moved:.3f-->: 1,600<!--=note_001.rows[rank_own=1].duplicates_of_others:,--> of the 1,702<!--=note_001.rows[rank_own=1].front_points:,--> points on its fronts coincide with points submitted earlier by others, and the remaining ones are dominated. The second, MehmetAkifOltulu, moved it by 0.429<!--=note_001.rows[rank_own=2].moved:.3f-->; 1,156<!--=note_001.rows[rank_own=2].duplicates_of_others:,--> of its 1,181<!--=note_001.rows[rank_own=2].front_points:,--> front points are earlier points of others. phanerozoic, who moved the front most after the first submission, ranks fifth by own hypervolume. leifmagnus, thirteenth by own hypervolume with 160.118<!--=note_001.rows[rank_own=13].own_hv:.3f-->, added nothing.

<!--figure:moved-by-rank.svg-->

*Figure 2. Area added to the community front against rank by own hypervolume, one bar per solver.*

| Rank by own hypervolume | Solver | Own hypervolume | Frontier moved | Holds today | Front points | Earlier points of others |
|---:|---|---:|---:|---:|---:|---:|
| 1 | SII-LWY | 285.271<!--=note_001.rows[rank_own=1].own_hv:.3f--> | 0.000<!--=note_001.rows[rank_own=1].moved:.3f--> | 0.000<!--=note_001.rows[rank_own=1].exclusive:.3f--> | 1,702<!--=note_001.rows[rank_own=1].front_points:,--> | 1,600<!--=note_001.rows[rank_own=1].duplicates_of_others:,--> |
| 2 | MehmetAkifOltulu | 285.248<!--=note_001.rows[rank_own=2].own_hv:.3f--> | 0.429<!--=note_001.rows[rank_own=2].moved:.3f--> | 0.368<!--=note_001.rows[rank_own=2].exclusive:.3f--> | 1,181<!--=note_001.rows[rank_own=2].front_points:,--> | 1,156<!--=note_001.rows[rank_own=2].duplicates_of_others:,--> |
| 3 | forge-fusion | 284.548<!--=note_001.rows[rank_own=3].own_hv:.3f--> | 1.480<!--=note_001.rows[rank_own=3].moved:.3f--> | 0.846<!--=note_001.rows[rank_own=3].exclusive:.3f--> | 380<!--=note_001.rows[rank_own=3].front_points:,--> | 0<!--=note_001.rows[rank_own=3].duplicates_of_others:,--> |
| 4 | AnonymousAussie | 283.326<!--=note_001.rows[rank_own=4].own_hv:.3f--> | 33.067<!--=note_001.rows[rank_own=4].moved:.3f--> | 0.194<!--=note_001.rows[rank_own=4].exclusive:.3f--> | 191<!--=note_001.rows[rank_own=4].front_points:,--> | 0<!--=note_001.rows[rank_own=4].duplicates_of_others:,--> |
| 5 | phanerozoic | 249.674<!--=note_001.rows[rank_own=5].own_hv:.3f--> | 78.371<!--=note_001.rows[rank_own=5].moved:.3f--> | 0.000<!--=note_001.rows[rank_own=5].exclusive:.3f--> | 21,607<!--=note_001.rows[rank_own=5].front_points:,--> | 965<!--=note_001.rows[rank_own=5].duplicates_of_others:,--> |
| 6 | Eppy@EP-Hard | 249.142<!--=note_001.rows[rank_own=6].own_hv:.3f--> | 1.248<!--=note_001.rows[rank_own=6].moved:.3f--> | 0.000<!--=note_001.rows[rank_own=6].exclusive:.3f--> | 688<!--=note_001.rows[rank_own=6].front_points:,--> | 0<!--=note_001.rows[rank_own=6].duplicates_of_others:,--> |
| 7 | Wenyang Li | 248.227<!--=note_001.rows[rank_own=7].own_hv:.3f--> | 1.040<!--=note_001.rows[rank_own=7].moved:.3f--> | 0.000<!--=note_001.rows[rank_own=7].exclusive:.3f--> | 783<!--=note_001.rows[rank_own=7].front_points:,--> | 626<!--=note_001.rows[rank_own=7].duplicates_of_others:,--> |
| 8 | mmdeuss | 242.936<!--=note_001.rows[rank_own=8].own_hv:.3f--> | 3.850<!--=note_001.rows[rank_own=8].moved:.3f--> | 0.000<!--=note_001.rows[rank_own=8].exclusive:.3f--> | 442<!--=note_001.rows[rank_own=8].front_points:,--> | 0<!--=note_001.rows[rank_own=8].duplicates_of_others:,--> |
| 9 | mart1401 | 233.744<!--=note_001.rows[rank_own=9].own_hv:.3f--> | 0.023<!--=note_001.rows[rank_own=9].moved:.3f--> | 0.023<!--=note_001.rows[rank_own=9].exclusive:.3f--> | 49<!--=note_001.rows[rank_own=9].front_points:,--> | 2<!--=note_001.rows[rank_own=9].duplicates_of_others:,--> |
| 10 | canyon-ant | 205.821<!--=note_001.rows[rank_own=10].own_hv:.3f--> | 19.474<!--=note_001.rows[rank_own=10].moved:.3f--> | 0.000<!--=note_001.rows[rank_own=10].exclusive:.3f--> | 43<!--=note_001.rows[rank_own=10].front_points:,--> | 0<!--=note_001.rows[rank_own=10].duplicates_of_others:,--> |
| 11 | davidkh | 187.912<!--=note_001.rows[rank_own=11].own_hv:.3f--> | 7.028<!--=note_001.rows[rank_own=11].moved:.3f--> | 0.000<!--=note_001.rows[rank_own=11].exclusive:.3f--> | 200<!--=note_001.rows[rank_own=11].front_points:,--> | 191<!--=note_001.rows[rank_own=11].duplicates_of_others:,--> |
| 12 | scadena-pf | 178.955<!--=note_001.rows[rank_own=12].own_hv:.3f--> | 132.880<!--=note_001.rows[rank_own=12].moved:.3f--> (includes the first submission) | 0.000<!--=note_001.rows[rank_own=12].exclusive:.3f--> | 60<!--=note_001.rows[rank_own=12].front_points:,--> | 0<!--=note_001.rows[rank_own=12].duplicates_of_others:,--> |
| 13 | leifmagnus | 160.118<!--=note_001.rows[rank_own=13].own_hv:.3f--> | 0.000<!--=note_001.rows[rank_own=13].moved:.3f--> | 0.000<!--=note_001.rows[rank_own=13].exclusive:.3f--> | 212<!--=note_001.rows[rank_own=13].front_points:,--> | 0<!--=note_001.rows[rank_own=13].duplicates_of_others:,--> |
| 14 | doublemcyber | 138.722<!--=note_001.rows[rank_own=14].own_hv:.3f--> | 0.759<!--=note_001.rows[rank_own=14].moved:.3f--> | 0.000<!--=note_001.rows[rank_own=14].exclusive:.3f--> | 84<!--=note_001.rows[rank_own=14].front_points:,--> | 0<!--=note_001.rows[rank_own=14].duplicates_of_others:,--> |
| 15 | CreativeEngineer | 135.418<!--=note_001.rows[rank_own=15].own_hv:.3f--> | 1.917<!--=note_001.rows[rank_own=15].moved:.3f--> | 0.000<!--=note_001.rows[rank_own=15].exclusive:.3f--> | 16<!--=note_001.rows[rank_own=15].front_points:,--> | 15<!--=note_001.rows[rank_own=15].duplicates_of_others:,--> |
| 16 | NianRan1 | 133.500<!--=note_001.rows[rank_own=16].own_hv:.3f--> | 3.704<!--=note_001.rows[rank_own=16].moved:.3f--> | 0.000<!--=note_001.rows[rank_own=16].exclusive:.3f--> | 16<!--=note_001.rows[rank_own=16].front_points:,--> | 0<!--=note_001.rows[rank_own=16].duplicates_of_others:,--> |

Kendall's τ between the two rankings is −0.10<!--=note_001.kendall_tau_own_vs_moved:.2f-->: knowing a solver's rank by own hypervolume says almost nothing about how much they moved the front. Today's front is held by four solvers (forge-fusion, MehmetAkifOltulu, AnonymousAussie and mart1401). Removing everything any one of them submitted first would cost at most 0.85<!--=note_001.max_exclusive:.2f--> of 285.27<!--=note_001.community_hv:.2f-->, because the front is now dense: when one solver's points go, points of others that they had dominated take their place.

## Robustness

- **Order of submissions.** The replay uses submission times as recorded on Hugging Face. No two S3 submissions were made in the same minute, so the order is unambiguous.
- **What counts as a duplicate.** Raising the matching tolerance from 10⁻⁹ to 10⁻⁶ changes one solver's count by one point; the duplicates are exact copies.
- **The size of τ.** τ is computed over all 16 solvers. Solvers who added nothing tie at the bottom of the "moved" ranking, which pulls τ toward zero; the disagreement among the solvers at the top is the stronger finding.

## What this does and does not show

It shows that own hypervolume measures who holds the front, which a union of public submissions does. It does not measure who found it. Resubmitting known points is allowed on the public board and can be a fair way to report a merged result; nothing here suggests otherwise.

## What Ignition does

Ignition credits a multi-objective submission with the hypervolume it adds to the community front at the moment it is verified, and caps a submission at 64 boundaries so that new points have to be chosen rather than dumped. The leaderboard for [track S3](/board/s3-mhd-stable) ranks by that credit and shows own hypervolume beside it. It does not credit the area of the very first submission, which had nothing to improve on, so scadena-pf appears there with the 3.08 its second submission added.

## Reproduce

The data and both figures regenerate from the records repository:

```
python -m arena.reports build --repo ignition-records --slug note-001-own-hypervolume
python -m arena.reports build --repo ignition-records --check   # fails if anything here is out of date
```

The analysis is `analysis/note_001_s3_credit.py` in the Ignition code repository; its output is `data/note_001.json`.

## Corrections

**29 November 2026.** The first version computed each submission's points from the platform's search index, which kept only some of them. Recomputed from the records repository, whose points reproduce every official score, the numbers changed:

- the data covers 71 submissions from 16 solvers, not 70 from 15; leifmagnus was missing;
- Kendall's τ is −0.10, not −0.22;
- SII-LWY has 1,702 front points, of which 1,600 are earlier points of others, not 712 of 712;
- the first submission dominated 129.80, not 132.88 (that was scadena-pf's total), so 155.47 was added since, of which 84 percent came from three solvers, not 86 percent of 152.39;
- several own hypervolumes in the table changed, the largest being mmdeuss (242.936, not 220.393), which moves mmdeuss from ninth to eighth.

The conclusion is unchanged. The build now reads the records directly.

**29 November 2026, later.** "Holds today" was computed by removing a solver's points from the final front only, so points of others that the solver's points had dominated could not come back. Recomputed from all submitted points: forge-fusion holds 0.846, not 0.867; MehmetAkifOltulu 0.368, not 0.371; AnonymousAussie 0.194, not 0.195; mart1401 0.023, not 0.025 (the old value was larger than what mart1401 added, which is impossible). The largest loss from removing one solver is 0.85, not 0.87. Every number in this note that comes from the data is now checked against it by CI, together with the data file and the figures.

[^bench]: Proxima Fusion, ConStellaration leaderboard, Hugging Face. https://huggingface.co/spaces/proxima-fusion/constellaration-bench
[^cs]: S. A. Cadena, A. Merlo, E. Laude et al., "ConStellaration: A dataset of QI-like stellarator plasma boundaries and optimized configurations", arXiv:2506.19583, 2025. https://arxiv.org/abs/2506.19583
[^hv]: E. Zitzler and L. Thiele, "Multiobjective evolutionary algorithms: a comparative case study and the strength Pareto approach", IEEE Transactions on Evolutionary Computation 3(4), 257–271, 1999.
[^kendall]: M. G. Kendall, "A new measure of rank correlation", Biometrika 30(1/2), 81–93, 1938.
