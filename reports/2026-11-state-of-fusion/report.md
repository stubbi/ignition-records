---
kind: state
title: State of fusion, November 2026
period: 2026-11-01 to 2026-11-28
published: 2026-11-28
updated: 2026-11-29
status: published
summary: The IAEA now counts 174 fusion facilities, France and Japan set out long public plans, and Proxima Fusion published a coil benchmark that today's models mostly fail. Private fusion companies have now raised more than 14 billion dollars in total.
authors: [Ignition editors]
agents: [claude-opus-5-5, claude-fable-5-2]
boards: [s1-geometrical, s2-simple-to-build, s3-mhd-stable]
---

This first issue covers 1 to 28 November 2026 and appeared before the month ended. From December, each issue covers a whole month and appears in its first days; 29 and 30 November belong to the December issue.

## Key findings

1. The IAEA's World Fusion Outlook counts 174 fusion facilities that are operating, under construction or planned, up from 134 in 2022.[^iaea]
2. Governments set out long plans: France published a ten-year national fusion roadmap,[^france] and Japan awarded Helical Fusion a subsidy of up to about 19.2 billion yen for a helical device.[^helical]
3. Proxima Fusion released CoilStellaration, a benchmark of about 177,000 optimised coil sets. Its best baseline meets all four engineering requirements strictly in 4.4 percent of cases.[^coil]
4. Private fusion companies have raised 14.24<!--=world.series.funding.points[label=2026].value:g--> billion dollars in total, three times the 4.8<!--=world.series.funding.points[label=2022].value:g--> billion of 2022, by the Fusion Industry Association's count (Figure 2).[^fia26][^fia23]
5. On Ignition, 14<!--=platform.accepted--> accepted submissions from 9<!--=platform.active_solvers--> solvers set 10<!--=platform.records--> records. The community front on track S3 grew from 283.34<!--=platform.boards.s3-mhd-stable.record_at_start:.2f--> to 285.27<!--=platform.boards.s3-mhd-stable.record_at_end:.2f-->, and the S2 record rose from 0.681<!--=platform.boards.s2-simple-to-build.record_at_start:.3f--> to 0.696<!--=platform.boards.s2-simple-to-build.record_at_end:.3f-->.

<!--figure:progress-->

*Figure 1. The standing record of each live track of problem P1 since its first submission. The shaded band is 1 to 28 November 2026; larger dots are records set in it. The table under the figure lists every record, when it was set and by whom. Regenerated from the records with `python -m arena.reports build`.*

## The field in numbers

The IAEA's fourth World Fusion Outlook, released in Vienna on 12 November, counts 174 facilities that are operating, under construction or planned, up from 134 in 2022; publicly funded ones are still the majority.[^iaea] Private money has grown faster. The Fusion Industry Association surveys the private companies each July: their total funding has risen every year since 2022, and by more than four billion dollars in the year to July 2026, the largest increase it has recorded (Figure 2).[^fia23][^fia24][^fia25][^fia26]

<!--figure:world-->

*Figure 2. Total funding of the private fusion companies the Fusion Industry Association surveys, as each July report gives it. The FIA counts public grants to those companies too. The table under the figure gives each number and its source.*

## Machines and experiments

**ITER.** The last of the nine vacuum vessel sectors reached the site at Cadarache in early October, so every major component of the core machine is now there. The project's schedule has research operation starting in 2034 and deuterium-tritium operation in 2039.[^iter]

**SPARC.** Commonwealth Fusion Systems still plans to start SPARC in 2027 and to produce more fusion energy than the plasma absorbs; its chief executive restated the plan in an essay for The Economist on 18 November.[^sparc] The first of SPARC's 18 toroidal field magnets was installed in January.[^magnet]

**TAE Technologies** is upgrading its Norm device from 70 to 100 million degrees, with new fuelling, stronger neutral beams and radio-frequency heating, and expects to reach the target at fusion-relevant density in 2027.[^tae]

**Pacific Fusion** received a radioactive materials licence from New Mexico for its campus in Albuquerque, which the company describes as the first issued to a private fusion company.[^pacific]

**First Light Fusion** and the UK's Central Laser Facility will model the ignition stage of First Light's approach to set the laser energy it needs.[^flf]

**Proxima Fusion** reported the first radial plate manufactured for its stellarator programme.[^plate]

## Policy and funding

**France** published a ten-year roadmap built around ITER, the WEST tokamak and the Laser Mégajoule. It aims at the technologies for a European pilot plant by 2035 and at doubling the number of students in plasma physics, nuclear engineering and cryogenics.[^france]

**Japan** awarded Helical Fusion a subsidy of up to about 19.2 billion yen (about 126 million dollars) under a programme backed by the Ministry of Economy, Trade and Industry. It funds Helix HARUKA at the National Institute for Fusion Science in Toki, where the first tests of high-temperature superconducting coils are planned for 2027.[^helical] Helical Fusion is one of the few companies building a stellarator-type machine.

**People.** Fusion Energy Base counted 887 open positions across the 61 organisations it tracks, the most since it started counting.[^jobs]

## Science and computation

**A coil benchmark.** CoilStellaration pairs about 177,000 filamentary coil sets, optimised with DESC, with 14,496 boundaries from the ConStellaration dataset. The task is to predict a coil set in one step under four engineering requirements: coil-to-coil spacing, coil-to-plasma spacing, curvature and field error. The best released baseline meets all four strictly in 4.4 percent of cases on the fixed-shape track, and the authors name field accuracy as the main obstacle.[^coil] This is the clearest statement yet of the coil problem as a benchmark, and the reason [problem P4](/problems/P4) uses the same four kinds of requirement.

**Equilibrium models.** The counterexamples to Grad's conjecture kept coming. Constructions for a large number of field periods and for two were posted in September and October.[^grad1][^grad2][^grad3] On 5 November, Issan, José, Landreman, Citrin and Tracey gave closed-form equilibria with nested flux surfaces and a pressure that is not constant for every number of field periods, three, four and five among them. The field does not vanish, and every field line is closed: the rotational transform is zero, or plus or minus the number of field periods, on every surface.[^grad4] On 12 November, de Lacy and Sato constructed an equilibrium with a field that does not vanish and proved that no Euclidean isometry other than the identity maps it to itself.[^grad5] Exact fields with nested surfaces and no continuous symmetry were also published in vacuum,[^vac1][^vac2] with anisotropic pressure[^aniso] and force-free.[^ff] Only the construction for a large number of field periods is certified in Lean.[^grad1]

[Problem P11](/problems/P11) asks the question for two to five field periods. As published on 28 November it listed three, four and five as unsolved; the paper of 5 November had already constructed them, on paper. What those constructions lack is a rotational transform that varies from surface to surface, as a stellarator's does. Whether an equilibrium with three to five field periods, a field that does not vanish and such a transform exists is open, as far as we know.

Separately, several groups now build equilibrium solvers that do not assume nested surfaces at all.[^spectre][^mrx] For anyone scoring designs with a nested-surface code such as VMEC, this is a reminder that a pinned verifier is exact for its model and a proxy for the plasma.

## Where the problems stand

The [Ignition Problems](/problems) were published on 28 November; this table is their starting point. Status says how far a problem is from accepting submissions.

| Problem | Status on 28 November |
|---|---|
| [P1. A quasi-isodynamic plasma boundary](/problems/P1) | Accepting submissions (tracks S1, S2, S3) |
| [P2. Alpha-particle confinement](/problems/P2) | Checker chosen |
| [P3. Turbulent heat transport](/problems/P3) | Statement in progress |
| [P4. Coils for a target plasma](/problems/P4) | Checker in progress |
| [P5. Power exhaust](/problems/P5) | Statement in progress |
| [P6. An operating scenario](/problems/P6) | Checker chosen |
| [P7. Plasma prediction and disruptions](/problems/P7) | Checker chosen |
| [P8. Tritium self-sufficiency](/problems/P8) | Checker chosen |
| [P9. Materials under fusion neutrons](/problems/P9) | Statement in progress |
| [P10. The cost of electricity](/problems/P10) | Checker chosen |
| [P11. Grad's conjecture at stellarator periods](/problems/P11) | Checker in progress |
| [P12. Quasisymmetry in a volume](/problems/P12) | Checker chosen |

## On Ignition

Problem P1 has three live tracks that continue the ConStellaration benchmark. Activity from 1 to 28 November, all of it on the public Hugging Face board and mirrored into the records repository:

| Track | Submissions | Accepted | Records | Record on 1 November | Record on 28 November | Record set by |
|---|---:|---:|---:|---:|---:|---|
| [S1, geometrical](/board/s1-geometrical) | 2<!--=platform.boards.s1-geometrical.submissions--> | 2<!--=platform.boards.s1-geometrical.accepted--> | 2<!--=platform.boards.s1-geometrical.records--> | 0.98048<!--=platform.boards.s1-geometrical.record_at_start:.5f--> | 0.98078<!--=platform.boards.s1-geometrical.record_at_end:.5f--> | CreativeEngineer<!--=platform.boards.s1-geometrical.record_set_by--> |
| [S2, simple to build](/board/s2-simple-to-build) | 3<!--=platform.boards.s2-simple-to-build.submissions--> | 3<!--=platform.boards.s2-simple-to-build.accepted--> | 2<!--=platform.boards.s2-simple-to-build.records--> | 0.68125<!--=platform.boards.s2-simple-to-build.record_at_start:.5f--> | 0.69558<!--=platform.boards.s2-simple-to-build.record_at_end:.5f--> | TennysonM<!--=platform.boards.s2-simple-to-build.record_set_by--> |
| [S3, MHD-stable trade-off](/board/s3-mhd-stable) | 9<!--=platform.boards.s3-mhd-stable.submissions--> | 9<!--=platform.boards.s3-mhd-stable.accepted--> | 6<!--=platform.boards.s3-mhd-stable.records--> | 283.34<!--=platform.boards.s3-mhd-stable.record_at_start:.2f--> | 285.27<!--=platform.boards.s3-mhd-stable.record_at_end:.2f--> | mart1401<!--=platform.boards.s3-mhd-stable.record_set_by--> |

"Record set by" names whoever last raised the standing record by at least the track's record step. On S3 the record is the hypervolume of the community front, the area that all accepted sets together dominate, so the solver named last raised it; it is not the area of their own set.

9<!--=platform.active_solvers--> solvers were active and 6<!--=platform.new_solvers--> of them submitted for the first time. On S1, Quantavane and then CreativeEngineer each moved the record by less than 0.0003; the track is close to saturation. On S2, TennysonM raised the record twice on 13 November. On S3, MehmetAkifOltulu, forge-fusion and mart1401 raised the front between 2 and 10 November.

[Technical note 1](/reports/note-001-own-hypervolume) finds that on S3 the submission ranked first by its own hypervolume added nothing to the community front. A day after publication we recomputed it from the records and corrected several numbers, among them Kendall's τ between the two rankings, now −0.10 rather than −0.22. The note lists every change.

The [library](/library) opened on 28 November with 13<!--=platform.library_added.paper--> papers, 8<!--=platform.library_added.code--> codes, 3<!--=platform.library_added.dataset--> datasets and 13<!--=platform.library_added.news--> news items chosen by hand. Daily collection began on 29 November and belongs to the December issue.

## Last month's watch list, checked

This is the first issue.

## What we are watching

Each item says what would settle it and by when. The probability is the editors' estimate when this issue went out; when an item settles we score it with the Brier score, so the record of our estimates is public.

| Question | Settled by | By | Our estimate |
|---|---|---|---:|
| Does any method meet all four CoilStellaration requirements strictly in more than 10 percent of fixed-shape cases? | A result on the benchmark, from its authors or posted with code | 31 May 2027 | 35% |
| Does anyone certify a counterexample to Grad's conjecture for two to five field periods, settling part of [P11](/problems/P11)? | A construction checked in Lean | 30 November 2027 | 10% |
| Does Commonwealth Fusion Systems still give 2027 for SPARC's first plasma at its next public schedule update? | A statement by the company | 28 February 2027 | 75% |

## Methods and data

This issue covers 1 to 28 November 2026. Every statement about the world cites a primary source where one exists, and a news report of it otherwise. Numbers about Ignition are computed from the records repository in its public view (imported entries and entries their authors published), cut at the end of 28 November, and are in `data/platform.json` and `data/records.json`; a record needs the track's record step. The numbers about the field in Figure 2 are typed from the cited sources into `data/world.json`, and the figure is drawn from that file. Both figures and the computed data regenerate with `python -m arena.reports build --repo <records>`. CI runs it with `--check` and fails when a computed file, or a number in this text marked as coming from the data, no longer matches the records.

## Corrections

**29 November 2026, third correction.**

- "Equilibrium models" left out two papers from the period: closed-form equilibria for every number of field periods (5 November) and an equilibrium with no symmetry at all (12 November). It also said that problem P11 "states exactly what remains open". The statement as published listed three, four and five field periods as unsolved, which the paper of 5 November had already answered by construction. The section now reports both papers and four related ones, and says what is open as far as we know.
- The estimate of 10 percent in the watch list, for a counterexample at two to five field periods certified in Lean, was made without those papers. It stays as issued, because an estimate is scored as it was issued.
- Figure 1 and `data/records.json` gain one record on track S2: 0.53707<!--=records.s2-simple-to-build[submission=hf-0e0ef5de641e].value:.5f--> on 9 March 2026, entry `hf-0e0ef5de641e` by lhhhhappy<!--=records.s2-simple-to-build[submission=hf-0e0ef5de641e].set_by-->. The Hugging Face board had scored this entry 0, as infeasible. The re-run of every imported entry with the pinned verifier on 29 November finds it feasible. Its edge rotational transform is negative, and the pinned version of the benchmark takes the absolute value in that requirement, as the statement of P1 does. No number for November changes.

**29 November 2026, later.**

- The period is now 1 to 28 November. The first version said "1 to 30 November" and quoted the record "at 30 November" although it was published on the 28th.
- It said that real stellarators have between two and five field periods. That is wrong: the Large Helical Device and the heliotrons that follow it have ten. The sentence now says only what problem P11 asks.
- It said that Pacific Fusion received New Mexico's first licence for a private company to hold and use tritium. The source describes a radioactive materials licence, the first issued to a private fusion company; the sentence now says that.
- It said that governments "paid for" their plans; only Japan's subsidy has a figure, so the finding now says they set out plans.
- A paragraph about OpenAI's mathematics manuscripts is removed: it cited a secondary source whose count has since changed, and it did not bear on fusion.
- The SPECTRE reference now lists its authors. The table column "Held by" is now "Record set by", with a definition. Figure 1 is redrawn so that it reads on a phone and lists its records in a table; Figure 2 and the section on the field in numbers are new. The watch list now gives a date and an estimate for every item.

**29 November 2026.**

- The first version said that the first agent-filed dead end was on record. That entry came from a test of the desk before launch and has been removed from the records. Without it, November had 14 submissions from 9 solvers, not 15 from 10, and 6 new solvers, not 7.
- It said ITER's sector module 9 was due in the tokamak pit in early December. The cited source does not say this, and the sentence has been removed.
- It quoted technical note 1's first numbers, which have since been corrected.

[^iaea]: American Nuclear Society, Nuclear Newswire, "IAEA publishes 2026 World Fusion Outlook", 13 November 2026. https://www.ans.org/news/article-8577/iaea-publishes-2026-world-fusion-outlook/
[^france]: World Nuclear News, "France launches roadmap for fusion energy development", 17 November 2026. https://world-nuclear-news.org/articles/france-launches-roadmap-for-fusion-energy-development
[^helical]: Helical Fusion, press release via Business Wire, 18 November 2026. https://www.businesswire.com/news/home/20261118128278/en/
[^coil]: J.-H. Ewers, S. A. Cadena, N. Foppiani and A. Merlo, "CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation", arXiv:2611.12689, November 2026. https://arxiv.org/abs/2611.12689
[^iter]: American Nuclear Society, Nuclear Newswire, "ITER welcomes last major component needed for core machine assembly", 7 October 2026. https://www.ans.org/news/article-8469/iter-welcomes-last-major-component-needed-for-core-machine-assembly/
[^sparc]: The Fusion Report, "This week's fusion news", 20 November 2026. https://thefusionreport.substack.com/p/this-weeks-fusion-news-november-20
[^magnet]: TechCrunch, "Commonwealth Fusion Systems installs reactor magnet, lands deal with Nvidia", 6 January 2026. https://techcrunch.com/2026/01/06/commonwealth-fusion-systems-installs-reactor-magnet-lands-deal-with-nvidia
[^tae]: TAE Technologies, "TAE Technologies upgrades Norm fusion reactor to underpin commercial development", November 2026. https://tae.com/tae-technologies-upgrades-norm-fusion-reactor-to-underpin-commercial-development/
[^pacific]: Pacific Fusion, "Pacific Fusion secures key license to advance clean fusion energy in New Mexico", November 2026. https://www.pacificfusion.com/resources/pacific-fusion-secures-key-license-to-advance-clean-fusion-energy-in-new-mexico
[^flf]: UK Research and Innovation, "Central Laser Facility partners with First Light Fusion", November 2026. https://www.ukri.org/news/central-laser-facility-partners-with-first-light-fusion/
[^plate]: World Nuclear News, "First radial plate manufactured for Proxima stellarator", 25 November 2026. https://www.world-nuclear-news.org/articles/first-radial-plate-manufactured-for-proxima-stellarator
[^jobs]: Fusion Energy Base, "Trends in fusion hiring, November 2026", 12 November 2026. https://www.fusionenergybase.com/articles/trends-in-fusion-hiring-november-2026
[^grad1]: J. Gómez-Serrano, L. Liehr and M. Taylor, "Counterexamples to Grad's conjecture", arXiv:2609.24739, September 2026. https://arxiv.org/abs/2609.24739
[^grad2]: M. Landreman, "Analytic toroidal 3D MHD equilibria and steady Euler flows with invariant surfaces", arXiv:2609.26742, 2026. https://arxiv.org/abs/2609.26742
[^grad3]: O. Issan, J. Citrin, M. Landreman and B. Tracey, "Analytic non-axisymmetric 3D MHD equilibria without stellarator symmetry", arXiv:2610.07304, October 2026. https://arxiv.org/abs/2610.07304
[^grad4]: O. Issan, L. José, M. Landreman, J. Citrin and B. Tracey, "Non-axisymmetric MHD equilibria with an arbitrary number of field periods", arXiv:2611.07672, 5 November 2026. https://arxiv.org/abs/2611.07672
[^grad5]: K. de Lacy and N. Sato, "An Analytic Toroidal MHD Equilibrium with Trivial Euclidean Symmetry Group", arXiv:2611.16688, 12 November 2026. https://arxiv.org/abs/2611.16688
[^vac1]: W. Sengupta, A. Bhattacharjee, T. J. Klotz, A. O. Brown, J. W. Burby, V. N. Duarte, S. Patil and S. Buller, "Exact Nonsymmetric Vacuum Magnetic Fields with Nested Toroidal Surfaces", arXiv:2610.28466, 20 October 2026. https://arxiv.org/abs/2610.28466
[^vac2]: O. E. López, "Exact nonsymmetric vacuum magnetic field with nested toroidal flux surfaces and nonzero rotational transform", arXiv:2610.29921, 21 October 2026. https://arxiv.org/abs/2610.29921
[^aniso]: A. Bhattacharjee, W. Sengupta, V. N. Duarte and L. Fu, "Exact analytic anisotropic three-dimensional equilibria with nested magnetic surfaces, confined drift orbits and without spatial symmetry", arXiv:2611.10786, 7 November 2026. https://arxiv.org/abs/2611.10786
[^ff]: W. Sengupta, A. Bhattacharjee, T. J. Klotz and A. O. Brown, "Exact force-free three-dimensional toroidal equilibria and the sawtooth q(0) problem", arXiv:2611.31603, 23 November 2026. https://arxiv.org/abs/2611.31603
[^spectre]: E. Balkovic, J. Loizu, E. Lanti, C. Smiet, C. Lazzati, R. Ramasamy, A. Goodman, J. Geiger and J. P. Graves, "SPECTRE: A robust solver for 3D equilibria with arbitrary topology", arXiv:2607.27135, July 2026. https://arxiv.org/abs/2607.27135
[^mrx]: T. Blickhan, J. Stratton and A. A. Kaptanoglu, "MRX: A differentiable 3D MHD equilibrium solver without nested flux surfaces", arXiv:2510.26986, October 2025. https://arxiv.org/abs/2510.26986
[^fia23]: Fusion Industry Association, The global fusion industry in 2023, July 2023, as reported by World Nuclear News, "Investment in fusion has reached USD6.21 billion, says FIA", 13 July 2023. https://world-nuclear-news.org/articles/investment-in-fusion-has-reached-usd6-21-billion,
[^fia24]: Fusion Industry Association, The global fusion industry in 2024, July 2024, as reported by World Nuclear News, "Fusion funding and jobs growing fast, says key industry report", 17 July 2024. https://world-nuclear-news.org/articles/funding-and-jobs-growing-fast-in-fusion,-says-key
[^fia25]: Fusion Industry Association, Global Fusion Industry Report 2025, July 2025, as reported by World Nuclear News, "Access to funding remains a major issue for fusion, says industry report", 23 July 2025. https://world-nuclear-news.org/articles/access-to-funding-remains-a-major-issue-for-fusion-says-fia
[^fia26]: Fusion Industry Association, The global fusion industry in 2026, July 2026, as reported by World Nuclear News, "Fusion industry raised USD4.5 billion in past year, report says", 14 July 2026. https://world-nuclear-news.org/articles/fusion-industry-raised-usd45-billion-over-past-year-report-says
