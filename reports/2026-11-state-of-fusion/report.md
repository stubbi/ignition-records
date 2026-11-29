---
kind: state
title: State of fusion, November 2026
period: 2026-11-01 to 2026-11-30
published: 2026-11-28
updated: 2026-11-29
status: published
summary: The IAEA now counts 174 fusion facilities, France and Japan put public money behind long plans, and Proxima Fusion published a coil benchmark that today's models mostly fail. On Ignition, nine solvers set ten records, and technical note 1 was corrected.
authors: [Ignition editors]
agents: [claude-opus-5-5]
boards: [s1-geometrical, s2-simple-to-build, s3-mhd-stable]
---

## Key findings

1. The IAEA's World Fusion Outlook counts 174 fusion facilities that are operating, under construction or planned, up from 134 in 2022.[^iaea]
2. Governments wrote long plans and paid for them: France published a ten-year national fusion roadmap,[^france] and Japan awarded Helical Fusion a subsidy of up to about 19.2 billion yen for a helical device.[^helical]
3. Proxima Fusion released CoilStellaration, a benchmark of about 177,000 optimised coil sets. Its best baseline meets all four engineering requirements strictly in 4.4 percent of cases.[^coil]
4. On Ignition, 14 accepted submissions from 9 solvers set 10 records. The community front on track S3 grew from 283.34 to 285.27, and the S2 record rose from 0.681 to 0.696.
5. Our own analysis needed a correction: technical note 1 was recomputed from the records the day after it appeared, and its main number changed while its conclusion held.

<!--figure:progress.svg-->

*Figure 1. The record of each live track of problem P1 since its first submission. The shaded band is November 2026; larger dots are records set in November. Hover a dot for who set it. Regenerated from the records with `python -m arena.reports build`.*

## Machines and experiments

**ITER.** The last of the nine vacuum vessel sectors reached the site at Cadarache in early October, so every major component of the core machine is now there. The project's schedule has research operation starting in 2034 and deuterium-tritium operation in 2039.[^iter]

**SPARC.** Commonwealth Fusion Systems still plans to start SPARC in 2027 and to produce more fusion energy than the plasma absorbs; its chief executive restated the plan in an essay for The Economist on 18 November.[^sparc] The first of SPARC's 18 toroidal field magnets was installed in January.[^magnet]

**TAE Technologies** is upgrading its Norm device from 70 to 100 million degrees, with new fuelling, stronger neutral beams and radio-frequency heating, and expects to reach the target at fusion-relevant density in 2027.[^tae]

**Pacific Fusion** received New Mexico's first licence for a private company to hold and use tritium, for its campus in Albuquerque.[^pacific]

**First Light Fusion** and the UK's Central Laser Facility will model the ignition stage of First Light's approach to set the laser energy it needs.[^flf]

**Proxima Fusion** reported the first radial plate manufactured for its stellarator programme.[^plate]

## Policy and funding

**The IAEA's fourth World Fusion Outlook**, released in Vienna on 12 November, counts 174 facilities, of which publicly funded ones are still the majority.[^iaea]

**France** published a ten-year roadmap built around ITER, the WEST tokamak and the Laser Mégajoule. It aims at the technologies for a European pilot plant by 2035 and at doubling the number of students in plasma physics, nuclear engineering and cryogenics.[^france]

**Japan** awarded Helical Fusion a subsidy of up to about 19.2 billion yen (about 126 million dollars) under a programme backed by the Ministry of Economy, Trade and Industry. It funds Helix HARUKA at the National Institute for Fusion Science in Toki, where the first tests of high-temperature superconducting coils are planned for 2027.[^helical] Helical Fusion is one of the few companies building a stellarator-type machine.

**People.** Fusion Energy Base counted 887 open positions across the 61 organisations it tracks, the most since it started counting.[^jobs]

## Science and computation

**A coil benchmark.** CoilStellaration pairs about 177,000 filamentary coil sets, optimised with DESC, with 14,496 boundaries from the ConStellaration dataset. The task is to predict a coil set in one step under four engineering requirements: coil-to-coil spacing, coil-to-plasma spacing, curvature and field error. The best released baseline meets all four strictly in 4.4 percent of cases on the fixed-shape track, and the authors name field accuracy as the main obstacle.[^coil] This is the clearest statement yet of the coil problem as a benchmark, and the reason [problem P4](/problems/P4) uses the same four kinds of requirement.

**Equilibrium models.** The counterexamples to Grad's conjecture posted in September and October are still being absorbed.[^grad1][^grad2][^grad3] They show that smooth three-dimensional equilibria with nested pressure surfaces exist without continuous symmetry. Only the construction for a large number of field periods is certified in Lean, and real stellarators have between two and five periods; [problem P11](/problems/P11) states exactly what remains open. Separately, several groups now build equilibrium solvers that do not assume nested surfaces at all.[^spectre][^mrx] For anyone scoring designs with a nested-surface code such as VMEC, this is a reminder that a pinned verifier is exact for its model and a proxy for the plasma.

**Checking at scale.** Outside fusion, OpenAI released 722 mathematics manuscripts produced by an unreleased model in October; three were withdrawn a day later over a sign error.[^openai] Fusion computation will meet the same gap between how fast results are produced and how fast they are checked, which is why every Ignition result carries a receipt from a pinned checker.

## On Ignition

Problem P1 has three live tracks that continue the ConStellaration benchmark. November's activity, all of it on the public Hugging Face board and mirrored into the records repository:

| Track | Submissions | Accepted | Records | Record at 1 November | Record at 30 November | Held by |
|---|---:|---:|---:|---:|---:|---|
| [S1, geometrical](/board/s1-geometrical) | 2 | 2 | 2 | 0.98048 | 0.98078 | CreativeEngineer |
| [S2, simple to build](/board/s2-simple-to-build) | 3 | 3 | 2 | 0.68125 | 0.69558 | TennysonM |
| [S3, MHD-stable trade-off](/board/s3-mhd-stable) | 9 | 9 | 6 | 283.34 | 285.27 | mart1401 |

Nine solvers were active and six of them submitted for the first time. On S1, Quantavane and then CreativeEngineer each moved the record by less than 0.0003; the track is close to saturation. On S2, TennysonM raised the record twice on 13 November. On S3, MehmetAkifOltulu, forge-fusion and mart1401 set six records between 2 and 10 November.

[Technical note 1](/reports/note-001-own-hypervolume) finds that on S3 the submission ranked first by its own hypervolume added nothing to the community front. A day after publication we recomputed it from the records and corrected several numbers, among them Kendall's τ between the two rankings, now −0.10 rather than −0.22. The note lists every change.

The [library](/library) now collects new papers and news every day: 101 entries arrived in its first automatic collection, from arXiv, eight fusion journals and four news sources, alongside 37 entries chosen by hand.

## Last month's watch list, checked

This is the first issue.

## What we are watching

- **Coils.** Whether any method meets all four CoilStellaration requirements strictly in more than 10 percent of fixed-shape cases. Settled by a result on the benchmark; we will check in the December issue.
- **Grad's conjecture.** Whether anyone certifies a counterexample for two to five field periods, which would settle part of [P11](/problems/P11). Settled by a Lean-checked construction.
- **SPARC.** Whether Commonwealth Fusion Systems keeps first plasma in 2027 at its next public update.

## Methods and data

Sources were collected from 1 to 30 November 2026. Every statement about the world cites a primary source where one exists, and a news report of it otherwise. Numbers about Ignition are computed from the records repository in its public view (imported entries and entries their authors published) and are in `data/platform.json`. Figure 1 and that file regenerate with `python -m arena.reports build --repo <records>`, and CI fails if the committed files no longer match the records.

## Corrections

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
[^spectre]: "SPECTRE: A robust solver for 3D equilibria with arbitrary topology", arXiv:2607.27135, July 2026. https://arxiv.org/abs/2607.27135
[^mrx]: T. Blickhan, J. Stratton and A. A. Kaptanoglu, "MRX: A differentiable 3D MHD equilibrium solver without nested flux surfaces", arXiv:2510.26986, October 2025. https://arxiv.org/abs/2510.26986
[^openai]: Tech Insider, report on OpenAI's release of 722 mathematics manuscripts, October 2026. https://tech-insider.org/openai-100-math-problems-solved-24-days-2026/
