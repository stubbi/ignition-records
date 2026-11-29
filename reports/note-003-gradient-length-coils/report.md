---
kind: note
number: 3
title: The S2 objective predicts coil field error, and the gain ends before the records
published: 2026-11-29
status: published
summary: On 164,000 published coil sets, the gradient length that track S2 maximises predicts coil field error better than any other quantity problem P1 computes. Most of the gain comes below a gradient length of 6, and the leading S2 entries lie above every comparable shape in the data.
authors: [Ignition editors]
agents: [claude-fable-5-2]
boards: [s2-simple-to-build]
---

## Summary

Track S2 of [problem P1](/problems/P1) ranks plasma boundaries by their magnetic gradient length, as a stand-in for coils that are simple to build.[^p1][^kappel23] We tested the stand-in on 163,908<!--=note_003.desc_coil_sets:,--> published coil sets for 14,434<!--=note_003.desc_boundaries:,--> boundaries.[^coil][^cs] It carries real information: the longer the gradient length of a boundary, the lower the field error of its coils (Spearman's ρ = −0.53<!--=note_003.rho.all:.2f-->), and none of the other quantities P1 computes predicts as well. But most of the gain comes early. Below a gradient length of 6 the field error falls by 37<!--=note_003.bands[band=4 to 6].fall_per_unit_pct:.0f--> to 52<!--=note_003.bands[band=0 to 2].fall_per_unit_pct:.0f--> percent per unit; above 8 it falls by 16<!--=note_003.bands[band=8 to 10].fall_per_unit_pct:.0f--> percent per unit or less. And the test stops short of the board. None of the boundaries in the data would be admitted to S2, and the five leading S2 entries have gradient lengths of 13.6<!--=note_003.s2.leading_min_gradient_length:.1f--> to 13.9<!--=note_003.s2.record_gradient_length:.1f-->, above the largest value in the data for their number of field periods.

## Question

The S2 objective is the smallest value on the boundary of the magnetic gradient scale length, divided by the minor radius and multiplied by the number of field periods.[^p1] Kappel, Landreman and Malhotra introduced the gradient length and showed, for a set of stellarator configurations, that it goes with how far coils can be from the plasma.[^kappel23] For filament coils the relation holds when enough coil length is allowed.[^kappel26]

CoilStellaration, published this month, is a large public set of optimised coils: several coil sets for each of 14,496 boundaries, each under requirements drawn at random.[^coil] That makes a direct test possible. How well does the S2 objective predict the field error of a boundary's coils? And does the prediction reach the shapes that lead the S2 board?

## Data

**Coil sets.** The `results` table of the CoilStellaration data set has 266,549<!--=note_003.samples:,--> samples for 14,496<!--=note_003.boundaries:,--> boundaries.[^coildata] A sample is a boundary and a set of requirements: a smallest coil-to-plasma distance (between 0.5<!--=note_003.requirement_ranges.coil_plasma_distance_min:.1f--> and 1.0<!--=note_003.requirement_ranges.coil_plasma_distance_max:.1f--> minor radii), a smallest coil-to-coil distance, a largest curvature and a number of coils per half field period (4 to 8). For 163,908<!--=note_003.desc_coil_sets:,--> samples the table gives the metrics of a coil set optimised with the DESC code; these are the coil sets we use. They cover 14,434<!--=note_003.desc_boundaries:,--> boundaries, 10<!--=note_003.coil_sets_per_boundary_median:.0f--> coil sets per boundary at the median. The field error of a coil set is the mean over the boundary of |B·n|/|B|, the part of the coils' field that crosses the boundary instead of running along it.

**Boundaries.** The gradient length of each boundary is the value stored in the ConStellaration data set, computed by the benchmark's forward model.[^csdata] Among the 14,496<!--=note_003.boundaries:,--> boundaries it runs from 0.0<!--=note_003.gradient_length.min:.1f--> to 14.2<!--=note_003.gradient_length.max:.1f-->, with a median of 5.3<!--=note_003.gradient_length.median:.1f-->.

**The S2 board.** The gradient length and the number of field periods of the five leading entries, from the records.

Both data sets are under the MIT licence. The data file names the revision of each and the hash of every file read.

## Method

The requirements were drawn independently of the boundary: the correlation between the gradient length and each requirement is at most 0.07<!--=note_003.requirements_independent.largest_size:.2f--> in size. So an association between gradient length and field error is not produced by easier requirements for some shapes.

We measure the association with Spearman's rank correlation over all coil sets.[^spearman] The coil sets of one boundary are not independent of each other, so the 95 percent interval comes from resampling boundaries, 200<!--=note_003.rho.bootstrap_resamples--> times.

To see where along the range the field error changes, we cut the gradient length into bands two units wide. In each band we give the median field error and the change per unit of gradient length, from a straight line fitted to the logarithm of the field error.

A coil set *meets its requirements* when its smallest coil-to-plasma distance, its smallest coil-to-coil distance and its largest curvature are each within 1<!--=note_003.tolerance_pct:.0f--> percent of what was required. Only 9.5<!--=note_003.meets_pct:.1f--> percent of the coil sets do.

We repeat the correlation for the eight other quantities P1 computes for a boundary.

## Results

### Across all shapes

<!--figure:field-error-by-gradient-length.svg-->

*Figure 1. Field error of the published coil sets against the gradient length of their boundary, in bands two units wide. The line in each box is the median and the box holds the middle half of the coil sets. The vertical scale is logarithmic. The dashed line marks the largest gradient length in the data among boundaries with three field periods; the bar below the axis marks the five leading entries of track S2.*

Spearman's ρ between gradient length and field error is −0.525<!--=note_003.rho.all:.3f--> (95 percent interval −0.533<!--=note_003.rho.lo:.3f--> to −0.516<!--=note_003.rho.hi:.3f-->). Taking one number per boundary, the median field error of its coil sets, gives −0.71<!--=note_003.rho.boundary_level:.2f-->. The requirements explain 5<!--=note_003.variance.requirements_pct:.0f--> percent of the variance of the logarithm of the field error, the gradient length alone 28<!--=note_003.variance.gradient_length_alone_pct:.0f--> percent, and both together 35<!--=note_003.variance.requirements_and_gradient_length_pct:.0f--> percent.

| Quantity of the boundary | Spearman's ρ with field error |
|---|---:|
| Gradient length (the S2 objective) | −0.53<!--=note_003.single_predictors[metric=gradient length (the S2 objective)].rho:+.2f--> |
| Edge mirror ratio | +0.28<!--=note_003.single_predictors[metric=edge mirror ratio].rho:+.2f--> |
| Aspect ratio | −0.21<!--=note_003.single_predictors[metric=aspect ratio].rho:+.2f--> |
| Quasi-isodynamic residual | +0.20<!--=note_003.single_predictors[metric=quasi-isodynamic residual].rho:+.2f--> |
| Flux compression in bad curvature | −0.18<!--=note_003.single_predictors[metric=flux compression in bad curvature].rho:+.2f--> |
| Average triangularity | +0.13<!--=note_003.single_predictors[metric=average triangularity].rho:+.2f--> |
| Largest elongation | −0.11<!--=note_003.single_predictors[metric=largest elongation].rho:+.2f--> |
| Edge rotational transform per field period | −0.11<!--=note_003.single_predictors[metric=edge rotational transform per field period].rho:+.2f--> |
| Vacuum magnetic well | +0.01<!--=note_003.single_predictors[metric=vacuum magnetic well].rho:+.2f--> |

No other quantity that P1 computes comes close. The quasi-isodynamic residual, which S2 constrains, goes with a higher field error only weakly.

| Field periods | Boundaries | Coil sets | Spearman's ρ | 95 percent interval | Largest gradient length |
|---:|---:|---:|---:|---|---:|
| 2 | 1,563<!--=note_003.by_field_periods[n_field_periods=2].boundaries:,--> | 30,221<!--=note_003.by_field_periods[n_field_periods=2].coil_sets:,--> | −0.43<!--=note_003.by_field_periods[n_field_periods=2].rho:.2f--> | −0.46<!--=note_003.by_field_periods[n_field_periods=2].lo:.2f--> to −0.41<!--=note_003.by_field_periods[n_field_periods=2].hi:.2f--> | 9.98<!--=note_003.by_field_periods[n_field_periods=2].largest_gradient_length:.2f--> |
| 3 | 6,527<!--=note_003.by_field_periods[n_field_periods=3].boundaries:,--> | 78,906<!--=note_003.by_field_periods[n_field_periods=3].coil_sets:,--> | −0.54<!--=note_003.by_field_periods[n_field_periods=3].rho:.2f--> | −0.56<!--=note_003.by_field_periods[n_field_periods=3].lo:.2f--> to −0.53<!--=note_003.by_field_periods[n_field_periods=3].hi:.2f--> | 11.65<!--=note_003.by_field_periods[n_field_periods=3].largest_gradient_length:.2f--> |
| 4 | 3,053<!--=note_003.by_field_periods[n_field_periods=4].boundaries:,--> | 33,020<!--=note_003.by_field_periods[n_field_periods=4].coil_sets:,--> | −0.53<!--=note_003.by_field_periods[n_field_periods=4].rho:.2f--> | −0.55<!--=note_003.by_field_periods[n_field_periods=4].lo:.2f--> to −0.51<!--=note_003.by_field_periods[n_field_periods=4].hi:.2f--> | 12.63<!--=note_003.by_field_periods[n_field_periods=4].largest_gradient_length:.2f--> |
| 5 | 3,291<!--=note_003.by_field_periods[n_field_periods=5].boundaries:,--> | 21,761<!--=note_003.by_field_periods[n_field_periods=5].coil_sets:,--> | −0.66<!--=note_003.by_field_periods[n_field_periods=5].rho:.2f--> | −0.68<!--=note_003.by_field_periods[n_field_periods=5].lo:.2f--> to −0.65<!--=note_003.by_field_periods[n_field_periods=5].hi:.2f--> | 14.22<!--=note_003.by_field_periods[n_field_periods=5].largest_gradient_length:.2f--> |

### What a long gradient length buys

<!--figure:requirements-met-by-fifth.svg-->

*Figure 2. Share of coil sets that meet all three geometric requirements and have a field error under 1 percent, for each fifth of the coil sets ordered by the gradient length of their boundary.*

| Gradient length | Coil sets | Median field error | Field error under 1% | Meets requirements, field error under 1% | Coils at 0.9 minor radii or more: field error under 1% |
|---|---:|---:|---:|---:|---:|
| 0.0<!--=note_003.fifths[fifth=1].from:.1f--> to 3.8<!--=note_003.fifths[fifth=1].to:.1f--> | 32,783<!--=note_003.fifths[fifth=1].coil_sets:,--> | 3.26<!--=note_003.fifths[fifth=1].field_error_median_pct:.2f-->% | 25<!--=note_003.fifths[fifth=1].under_1pct:.0f-->% | 0.6<!--=note_003.fifths[fifth=1].good_pct:.1f-->% | 20<!--=note_003.fifths[fifth=1].far_under_1pct:.0f-->% |
| 3.8<!--=note_003.fifths[fifth=2].from:.1f--> to 5.0<!--=note_003.fifths[fifth=2].to:.1f--> | 32,785<!--=note_003.fifths[fifth=2].coil_sets:,--> | 0.68<!--=note_003.fifths[fifth=2].field_error_median_pct:.2f-->% | 59<!--=note_003.fifths[fifth=2].under_1pct:.0f-->% | 3.3<!--=note_003.fifths[fifth=2].good_pct:.1f-->% | 53<!--=note_003.fifths[fifth=2].far_under_1pct:.0f-->% |
| 5.0<!--=note_003.fifths[fifth=3].from:.1f--> to 5.9<!--=note_003.fifths[fifth=3].to:.1f--> | 32,781<!--=note_003.fifths[fifth=3].coil_sets:,--> | 0.42<!--=note_003.fifths[fifth=3].field_error_median_pct:.2f-->% | 71<!--=note_003.fifths[fifth=3].under_1pct:.0f-->% | 5.0<!--=note_003.fifths[fifth=3].good_pct:.1f-->% | 68<!--=note_003.fifths[fifth=3].far_under_1pct:.0f-->% |
| 5.9<!--=note_003.fifths[fifth=4].from:.1f--> to 7.1<!--=note_003.fifths[fifth=4].to:.1f--> | 32,778<!--=note_003.fifths[fifth=4].coil_sets:,--> | 0.33<!--=note_003.fifths[fifth=4].field_error_median_pct:.2f-->% | 76<!--=note_003.fifths[fifth=4].under_1pct:.0f-->% | 7.4<!--=note_003.fifths[fifth=4].good_pct:.1f-->% | 73<!--=note_003.fifths[fifth=4].far_under_1pct:.0f-->% |
| 7.1<!--=note_003.fifths[fifth=5].from:.1f--> to 14.2<!--=note_003.fifths[fifth=5].to:.1f--> | 32,781<!--=note_003.fifths[fifth=5].coil_sets:,--> | 0.25<!--=note_003.fifths[fifth=5].field_error_median_pct:.2f-->% | 82<!--=note_003.fifths[fifth=5].under_1pct:.0f-->% | 13.9<!--=note_003.fifths[fifth=5].good_pct:.1f-->% | 79<!--=note_003.fifths[fifth=5].far_under_1pct:.0f-->% |

From the lowest fifth to the highest, the median field error falls from 3.26<!--=note_003.fifths[fifth=1].field_error_median_pct:.2f--> to 0.25<!--=note_003.fifths[fifth=5].field_error_median_pct:.2f--> percent. The share of coil sets that meet their requirements with a field error under 1 percent rises from 0.6<!--=note_003.fifths[fifth=1].good_pct:.1f--> to 13.9<!--=note_003.fifths[fifth=5].good_pct:.1f--> percent, a factor of 25<!--=note_003.good_ratio_top_to_bottom:.0f-->. Among coil sets required to stay at least 0.9 minor radii from the plasma, the share with a field error under 1 percent rises from 20<!--=note_003.fifths[fifth=1].far_under_1pct:.0f--> to 79<!--=note_003.fifths[fifth=5].far_under_1pct:.0f--> percent.

### Where the gain ends

| Gradient length | Boundaries | Coil sets | Median field error | Change per unit | With three field periods: median field error | With three field periods: change per unit |
|---|---:|---:|---:|---:|---:|---:|
| 0 to 2 | 1,212<!--=note_003.bands[band=0 to 2].boundaries:,--> | 9,078<!--=note_003.bands[band=0 to 2].coil_sets:,--> | 15.78<!--=note_003.bands[band=0 to 2].median_pct:.2f-->% | −52<!--=note_003.bands[band=0 to 2].change_per_unit_pct:+.0f-->% | 17.85<!--=note_003.bands_three_periods[band=0 to 2].median_pct:.2f-->% | −51<!--=note_003.bands_three_periods[band=0 to 2].change_per_unit_pct:+.0f-->% |
| 2 to 4 | 3,078<!--=note_003.bands[band=2 to 4].boundaries:,--> | 28,068<!--=note_003.bands[band=2 to 4].coil_sets:,--> | 1.93<!--=note_003.bands[band=2 to 4].median_pct:.2f-->% | −51<!--=note_003.bands[band=2 to 4].change_per_unit_pct:+.0f-->% | 1.98<!--=note_003.bands_three_periods[band=2 to 4].median_pct:.2f-->% | −59<!--=note_003.bands_three_periods[band=2 to 4].change_per_unit_pct:+.0f-->% |
| 4 to 6 | 4,780<!--=note_003.bands[band=4 to 6].boundaries:,--> | 64,938<!--=note_003.bands[band=4 to 6].coil_sets:,--> | 0.49<!--=note_003.bands[band=4 to 6].median_pct:.2f-->% | −37<!--=note_003.bands[band=4 to 6].change_per_unit_pct:+.0f-->% | 0.47<!--=note_003.bands_three_periods[band=4 to 6].median_pct:.2f-->% | −41<!--=note_003.bands_three_periods[band=4 to 6].change_per_unit_pct:+.0f-->% |
| 6 to 8 | 3,323<!--=note_003.bands[band=6 to 8].boundaries:,--> | 41,781<!--=note_003.bands[band=6 to 8].coil_sets:,--> | 0.31<!--=note_003.bands[band=6 to 8].median_pct:.2f-->% | −16<!--=note_003.bands[band=6 to 8].change_per_unit_pct:+.0f-->% | 0.28<!--=note_003.bands_three_periods[band=6 to 8].median_pct:.2f-->% | −17<!--=note_003.bands_three_periods[band=6 to 8].change_per_unit_pct:+.0f-->% |
| 8 to 10 | 1,344<!--=note_003.bands[band=8 to 10].boundaries:,--> | 14,021<!--=note_003.bands[band=8 to 10].coil_sets:,--> | 0.25<!--=note_003.bands[band=8 to 10].median_pct:.2f-->% | −16<!--=note_003.bands[band=8 to 10].change_per_unit_pct:+.0f-->% | 0.26<!--=note_003.bands_three_periods[band=8 to 10].median_pct:.2f-->% | +22<!--=note_003.bands_three_periods[band=8 to 10].change_per_unit_pct:+.0f-->% |
| 10 to 12 | 531<!--=note_003.bands[band=10 to 12].boundaries:,--> | 4,646<!--=note_003.bands[band=10 to 12].coil_sets:,--> | 0.18<!--=note_003.bands[band=10 to 12].median_pct:.2f-->% | −12<!--=note_003.bands[band=10 to 12].change_per_unit_pct:+.0f-->% | fewer than 200 coil sets |  |
| 12 to 15 | 166<!--=note_003.bands[band=12 to 15].boundaries:,--> | 1,376<!--=note_003.bands[band=12 to 15].coil_sets:,--> | 0.16<!--=note_003.bands[band=12 to 15].median_pct:.2f-->% | −0.3<!--=note_003.bands[band=12 to 15].change_per_unit_pct:+.1f-->% | fewer than 200 coil sets |  |

The field error falls steeply at first: by about half for each unit of gradient length below 4. Between 6 and 12 it falls by 12<!--=note_003.bands[band=10 to 12].fall_per_unit_pct:.0f--> to 16<!--=note_003.bands[band=6 to 8].fall_per_unit_pct:.0f--> percent per unit, and in the highest band it does not fall. For boundaries with three field periods the fall ends sooner. Between 8 and 10 their field error rises with the gradient length, by 22<!--=note_003.bands_three_periods[band=8 to 10].change_per_unit_pct:.0f--> percent per unit in the fitted line, on 190<!--=note_003.bands_three_periods[band=8 to 10].boundaries--> boundaries.

The same shows in the ranks. Among the three-field-period boundaries in the top 5<!--=note_003.top_three_periods.share_pct--> percent by gradient length (from 7.79<!--=note_003.top_three_periods.from:.2f--> upward, 273<!--=note_003.top_three_periods.boundaries--> boundaries and 3,956<!--=note_003.top_three_periods.coil_sets:,--> coil sets), ρ is +0.09<!--=note_003.top_three_periods.rho:+.2f--> (95 percent interval +0.00<!--=note_003.top_three_periods.lo:+.2f--> to +0.17<!--=note_003.top_three_periods.hi:+.2f-->). Below that cut it is −0.54<!--=note_003.top_three_periods.rho_rest:.2f-->. Those boundaries have better coils than the rest: a median field error of 0.26<!--=note_003.top_three_periods.field_error_median_pct:.2f--> percent against 0.55<!--=note_003.top_three_periods.rest_field_error_median_pct:.2f-->. But among them a longer gradient length no longer goes with a lower field error.

### Where the S2 records are

All five leading entries of S2 have three field periods and gradient lengths between 13.61<!--=note_003.s2.leading_min_gradient_length:.2f--> and 13.91<!--=note_003.s2.record_gradient_length:.2f-->. The largest gradient length in the data for three field periods is 11.65<!--=note_003.s2.largest_gradient_length_three_periods:.2f-->. No boundary with three field periods in the data reaches even the lowest of the five.

By the metrics stored in the data set, none of the 14,496<!--=note_003.boundaries:,--> boundaries would be admitted to S2. The track requires a quasi-isodynamic residual of at most 10⁻⁴; the smallest in the data is 1.5e-04<!--=note_003.s2.smallest_residual:.1e-->. 61<!--=note_003.s2.all_but_residual--> boundaries meet the four other constraints.

So the leading S2 entries lie outside the tested shapes in two ways: they are more precisely quasi-isodynamic than any boundary with published coils, and their gradient length is longer than that of any such boundary with three field periods.

## Robustness

- **Another coil design method.** The data set also holds coil sets from REGCOIL. Over 179,364<!--=note_003.rho.regcoil_coil_sets:,--> of them, ρ is −0.42<!--=note_003.rho.regcoil:.2f-->.
- **Largest field error.** With the largest field error on the boundary in place of the mean, ρ is −0.54<!--=note_003.rho.largest_field_error:.2f-->.
- **The factor of field periods.** The S2 objective multiplies the gradient length by the number of field periods. Without that factor, ρ is −0.47<!--=note_003.rho.divided_by_field_periods:.2f-->; with it, −0.53<!--=note_003.rho.all:.2f-->. Within one number of field periods the factor makes no difference to the ranks.
- **The split of the data set.** ρ is −0.526<!--=note_003.rho.train:.3f--> on its training part and −0.506<!--=note_003.rho.eval:.3f--> on its evaluation part, which share no boundary.
- **One optimiser.** The field error is what DESC reached for each sample, which need not be the best possible. Five percent of all coil sets have a field error below 0.13<!--=note_003.field_error_floor_pct:.2f--> percent. If the optimiser has a floor near there, it would flatten the upper bands for a reason that has nothing to do with the shapes.
- **The range of the requirements.** No coil set was asked to stay further than one minor radius from the plasma. A longer gradient length may pay off for coils further out than that. These data cannot say.

## What this does and does not show

It shows that the S2 objective is a real stand-in. Across 14,434<!--=note_003.desc_boundaries:,--> shapes it predicts the field error of coils better than any other quantity P1 computes, and a boundary in the highest fifth is 25<!--=note_003.good_ratio_top_to_bottom:.0f--> times as likely as one in the lowest to have a published coil set that meets its requirements at a field error under 1 percent.

It shows that the stand-in runs out. Most of what a longer gradient length buys, it buys below about 6. For three field periods, nothing in these data says that a gradient length of 10 gives better coils than one of 8.

It does not show that the leading S2 entries are poor shapes for coils. Nobody has published coils for them. They lie beyond the data, where the stand-in is untested, and a step of 0.1 in gradient length, which is 0.005 in S2 score and larger than three of the four gaps between the five leading entries, has no measured meaning for coils there.

It does not show cause. The gradient length goes together with other properties of a shape, and field error is one requirement of a coil set among several.

## What Ignition does

The S2 records stand; this note changes no score.

Two changes are proposed and open for comment on the pull request of this note and on the pages of the problems.

1. **Compute coils where the stand-in is untested.** Problem P4 takes the leading S2 entries among its target boundaries, so that coil sets exist for the shapes the board rewards.
2. **Replace the stand-in when the coil checker is pinned.** Once P4 accepts submissions, a joint track scores a boundary together with its coils, and the gradient length becomes a reported number, not the objective.

## Reproduce

The analysis is `code/note_003_gradient_length_coils.py` in the folder of this note, and the figures are drawn by `code/note_003_figures.py`. The same files are in the Ignition code repository under `analysis/`. The analysis reads the `results` files of CoilStellaration (0.3 GB) and the `data` files of ConStellaration (0.6 GB), downloaded from Hugging Face at the revisions named in `data/note_003.json`, and takes about a minute. It needs numpy, pandas and pyarrow, and the Ignition code repository on the Python path to read the records.

```
python code/note_003_gradient_length_coils.py --coils coilstellaration/results \
    --boundaries constellaration/data --records ignition-records --out data
python code/note_003_figures.py data/note_003.json figures
```

`data/note_003.json` holds every number in this note. CI checks every marked number in this text against it; it does not download the data sets.

## Corrections

None.

[^p1]: Ignition, "P1. A quasi-isodynamic plasma boundary", statement version 1.1, 29 November 2026. https://ignition.cafe/problems/P1
[^kappel23]: J. Kappel, M. Landreman and D. Malhotra, "The magnetic gradient scale length explains why certain plasmas require close external magnetic coils", arXiv:2309.11342, 2023. https://arxiv.org/abs/2309.11342
[^kappel26]: J. Kappel, M. Landreman, P. Jurašić et al., "How does the magnetic gradient scale length influence complexity of filamentary coils?", arXiv:2602.18974, February 2026. https://arxiv.org/abs/2602.18974
[^coil]: J.-H. Ewers, S. A. Cadena, N. Foppiani and A. Merlo, "CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation", arXiv:2611.12689, November 2026. https://arxiv.org/abs/2611.12689
[^cs]: S. A. Cadena, A. Merlo, E. Laude et al., "ConStellaration: A dataset of QI-like stellarator plasma boundaries and optimized configurations", arXiv:2506.19583, 2025. https://arxiv.org/abs/2506.19583
[^coildata]: Proxima Fusion, CoilStellaration data set, Hugging Face, revision 518e950. https://huggingface.co/datasets/proxima-fusion/coilstellaration
[^csdata]: Proxima Fusion, ConStellaration data set, Hugging Face, revision 3346bef. https://huggingface.co/datasets/proxima-fusion/constellaration
[^spearman]: C. Spearman, "The proof and measurement of association between two things", American Journal of Psychology 15(1), 72–101, 1904.
