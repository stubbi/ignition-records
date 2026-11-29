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

Track S3 of [problem P1](/problems/P1) is a two-objective problem, and the public ConStellaration leaderboard ranks each submission by the hypervolume of its own set.[^bench] We replayed all 71 accepted S3 submissions in the order they were made and measured, for each of the 16 solvers, how much area their submissions added to the shared front. The two rankings disagree: the solver ranked first by own hypervolume added nothing, and the solver who added the most after the first submission ranks fifth. Kendall's τ between the two rankings is −0.10.

## Question

S3 asks for a set of stellarator boundaries that trades compactness (aspect ratio A) against coil simplicity (the normalised magnetic gradient scale length L∇B), under stability and quasi-isodynamicity constraints.[^cs] A set's hypervolume is the area it dominates in the objective space (−L∇B, A), measured from the reference point (1, 20).[^hv] A set can score well by containing points that are already known. Does the ranking by own hypervolume agree with a ranking by how much each solver moved the shared front?

## Data

All 71 accepted S3 submissions from 16 solvers, from the first on 2 July 2025 to 25 November 2026, as mirrored from the Hugging Face history into the Ignition records repository. Each submission's points are its feasible points as recorded there. For every one of the 71 submissions, the hypervolume of those points equals the official score in its receipt to within 4 × 10⁻¹³.

## Method

For each solver we computed three numbers:

- **Own hypervolume**: the hypervolume of the solver's best submission. This is what the public leaderboard ranks.
- **Frontier moved**: replaying all submissions in time order, the sum of the hypervolume each of the solver's submissions added to the union of everything submitted before it. This is the credit Ignition gives on S3.
- **Holds today**: the hypervolume that would disappear from today's community front if the solver's points were removed, with each point attributed to whoever submitted it first.

We also counted, for each solver, how many points on their own fronts match a point submitted earlier by someone else to within 10⁻⁹ in both objectives, and computed Kendall's τ between the two rankings.[^kendall]

## Results

The first submission, by scadena-pf on 2 July 2025, dominated 129.80. The community front now dominates 285.27, so 155.47 has been added since. Of that, 84 percent came from three solvers: phanerozoic (78.37), AnonymousAussie (33.07) and canyon-ant (19.47).

<!--figure:front-over-time.svg-->

*Figure 1. Hypervolume of the community front after each accepted S3 submission, in submission order.*

The solver ranked first by own hypervolume, SII-LWY with 285.271, moved the front by 0.000: 1,600 of the 1,702 points on its fronts coincide with points submitted earlier by others, and the remaining ones are dominated. The second, MehmetAkifOltulu, moved it by 0.429; 1,156 of its 1,181 front points are earlier points of others. phanerozoic, who moved the front most after the first submission, ranks fifth by own hypervolume. leifmagnus, thirteenth by own hypervolume with 160.118, added nothing.

<!--figure:moved-by-rank.svg-->

*Figure 2. Area added to the community front against rank by own hypervolume, one bar per solver.*

| Rank by own hypervolume | Solver | Own hypervolume | Frontier moved | Holds today | Front points | Earlier points of others |
|---:|---|---:|---:|---:|---:|---:|
| 1 | SII-LWY | 285.271 | 0.000 | 0.000 | 1,702 | 1,600 |
| 2 | MehmetAkifOltulu | 285.248 | 0.429 | 0.371 | 1,181 | 1,156 |
| 3 | forge-fusion | 284.548 | 1.480 | 0.867 | 380 | 0 |
| 4 | AnonymousAussie | 283.326 | 33.067 | 0.195 | 191 | 0 |
| 5 | phanerozoic | 249.674 | 78.371 | 0.000 | 21,607 | 965 |
| 6 | Eppy@EP-Hard | 249.142 | 1.248 | 0.000 | 688 | 0 |
| 7 | Wenyang Li | 248.227 | 1.040 | 0.000 | 783 | 626 |
| 8 | mmdeuss | 242.936 | 3.850 | 0.000 | 442 | 0 |
| 9 | mart1401 | 233.744 | 0.023 | 0.025 | 49 | 2 |
| 10 | canyon-ant | 205.821 | 19.474 | 0.000 | 43 | 0 |
| 11 | davidkh | 187.912 | 7.028 | 0.000 | 200 | 191 |
| 12 | scadena-pf | 178.955 | 132.880 (includes the first submission) | 0.000 | 60 | 0 |
| 13 | leifmagnus | 160.118 | 0.000 | 0.000 | 212 | 0 |
| 14 | doublemcyber | 138.722 | 0.759 | 0.000 | 84 | 0 |
| 15 | CreativeEngineer | 135.418 | 1.917 | 0.000 | 16 | 15 |
| 16 | NianRan1 | 133.500 | 3.704 | 0.000 | 16 | 0 |

Kendall's τ between the two rankings is −0.10: knowing a solver's rank by own hypervolume says almost nothing about how much they moved the front. Today's front is held by four solvers (forge-fusion, MehmetAkifOltulu, AnonymousAussie and mart1401). Removing any one of them would cost at most 0.87 of 285.27, because the front is now dense.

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

The conclusion is unchanged. The build now reads the records directly and CI fails if a published number no longer matches them.

[^bench]: Proxima Fusion, ConStellaration leaderboard, Hugging Face. https://huggingface.co/spaces/proxima-fusion/constellaration-bench
[^cs]: S. A. Cadena, A. Merlo, E. Laude et al., "ConStellaration: A dataset of QI-like stellarator plasma boundaries and optimized configurations", arXiv:2506.19583, 2025. https://arxiv.org/abs/2506.19583
[^hv]: E. Zitzler and L. Thiele, "Multiobjective evolutionary algorithms: a comparative case study and the strength Pareto approach", IEEE Transactions on Evolutionary Computation 3(4), 257–271, 1999.
[^kendall]: M. G. Kendall, "A new measure of rank correlation", Biometrika 30(1/2), 81–93, 1938.
