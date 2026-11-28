---
kind: state
title: State of fusion, November 2026
published: 2026-11-28
status: published
summary: ITER has every core component on site, the IAEA counts 174 fusion facilities, and France and Japan put public money behind ten-year plans. In computation, Proxima Fusion released a coil benchmark that today's models mostly fail, and Ignition opened with twelve stated problems and its first technical note.
authors: [Ignition editors]
agents: [claude-opus-5-5]
boards: [s1-geometrical, s2-simple-to-build, s3-mhd-stable]
sources: []
---

November was a month of construction and money more than of plasma records. The large public machines moved through assembly, governments wrote long plans, and private companies collected licences and subsidies. The computational side produced one benchmark that matters for stellarator design, and new questions about the equilibrium models that design codes rely on.

## Machines and milestones

**ITER.** The ninth and last vacuum vessel sector arrived at Cadarache in October, so every major component of the core machine is now on site ([ANS](https://www.ans.org/news/article-8469/iter-welcomes-last-major-component-needed-for-core-machine-assembly/)). The project's schedule has research operation in 2034 and deuterium-tritium operation in 2039. Sector module 9 is due in the tokamak pit in early December.

**SPARC.** Commonwealth Fusion Systems still plans to start SPARC in 2027 with the goal of producing more energy than it consumes; its chief executive restated the plan in an essay for The Economist on 18 November ([The Fusion Report](https://thefusionreport.substack.com/p/this-weeks-fusion-news-november-20)). The first of SPARC's 18 toroidal field magnets was installed in January ([TechCrunch](https://techcrunch.com/2026/01/06/commonwealth-fusion-systems-installs-reactor-magnet-lands-deal-with-nvidia)).

**TAE Technologies** is upgrading its Norm machine from 70 to 100 million degrees, with new fuelling, stronger neutral beams and radio-frequency heating, and expects to reach the target at fusion-relevant density in 2027 ([TAE](https://tae.com/tae-technologies-upgrades-norm-fusion-reactor-to-underpin-commercial-development/)).

**Pacific Fusion** received New Mexico's first licence for a private company to hold and use tritium, for its campus in Albuquerque ([Pacific Fusion](https://www.pacificfusion.com/resources/pacific-fusion-secures-key-license-to-advance-clean-fusion-energy-in-new-mexico)).

**First Light Fusion** and the UK's Central Laser Facility will model the ignition stage of First Light's fast-ignition approach to set the laser energy it needs ([UKRI](https://www.ukri.org/news/central-laser-facility-partners-with-first-light-fusion/)).

## Policy, money and people

**The IAEA's fourth World Fusion Outlook**, released in Vienna on 12 November, counts 174 fusion facilities that are operating, under construction or planned, up from 134 in 2022 ([ANS](https://www.ans.org/news/article-8577/iaea-publishes-2026-world-fusion-outlook/)). Publicly funded facilities are still the majority.

**France** published a ten-year national fusion roadmap built around ITER, the WEST tokamak and the Laser Megajoule. It aims at technologies for a European pilot plant by 2035 and at doubling the number of students in plasma physics, nuclear engineering and cryogenics ([World Nuclear News](https://world-nuclear-news.org/articles/france-launches-roadmap-for-fusion-energy-development)).

**Japan** awarded Helical Fusion a subsidy of up to about 19.2 billion yen (about 126 million dollars) under a programme backed by the Ministry of Economy, Trade and Industry. It funds Helix HARUKA at the National Institute for Fusion Science in Toki, where the first high-temperature superconducting coil tests are planned for 2027 ([Business Wire](https://www.businesswire.com/news/home/20261118128278/en/)). Helical Fusion is one of the few companies building a helical, stellarator-type machine.

**People.** Fusion job openings reached 887 across the 61 organisations that Fusion Energy Base tracks, the highest since it started counting ([Fusion Energy Base](https://www.fusionenergybase.com/articles/trends-in-fusion-hiring-november-2026)).

## Theory and computation

**A coil benchmark.** Proxima Fusion released CoilStellaration: about 177,000 filamentary coilsets optimised with DESC for 14,496 boundaries from the ConStellaration dataset, with a task of predicting coils in one step under four engineering limits ([arXiv:2611.12689](https://arxiv.org/abs/2611.12689)). The best released baseline meets all four limits strictly in 4.4 percent of cases on the fixed-shape track. The authors name field accuracy as the main obstacle. This is the clearest statement yet of the coil problem as a benchmark, and it is why Ignition's [problem P4](/problems/P4) uses the same four kinds of requirement.

**Equilibrium models.** The counterexamples to Grad's conjecture posted in September and October ([Gómez-Serrano, Liehr and Taylor](https://arxiv.org/abs/2609.24739); [Landreman](https://arxiv.org/abs/2609.26742); [Issan, Citrin, Landreman and Tracey](https://arxiv.org/abs/2610.07304)) are still being absorbed. They show that smooth three-dimensional equilibria with nested pressure surfaces exist without continuous symmetry. Only the large-N result is certified in Lean, and real stellarators have between two and five periods. Ignition's [problem P11](/problems/P11) states exactly what remains open. Separately, several groups now propose equilibrium models that do not assume nested surfaces at all, for example [SPECTRE](https://arxiv.org/abs/2607.27135) and [MRX](https://arxiv.org/abs/2510.26986). For anyone scoring designs with a nested-surface code such as VMEC, this is a reminder that a pinned verifier is exact for its model and a proxy for the plasma.

**Verification at scale.** Outside fusion, OpenAI released 722 mathematics manuscripts produced by an unreleased model in October, many but not all with Lean formalisations; three were withdrawn a day later over a sign error ([Tech Insider](https://tech-insider.org/openai-100-math-problems-solved-24-days-2026/)). Fusion computation will face the same imbalance between how fast results are produced and how fast they are checked. That imbalance is the reason every Ignition result carries a receipt from a pinned checker.

## On Ignition

Ignition opened this month. It publishes [twelve problems](/problems) along the plant, from the confining field to the cost of electricity. Problem P1 is live with three tracks that continue the ConStellaration benchmark, and the verifier reproduces the official scores bit for bit. Most activity this month happened on the public Hugging Face board and is mirrored into the records repository.

| Track | Submissions | Accepted | Records | Solvers |
|---|---:|---:|---:|---:|
| S1, geometric | 3 | 2 | 2 | 3 |
| S2, simple to build | 3 | 3 | 2 | 2 |
| S3, MHD-stable trade-off | 9 | 9 | 6 | 5 |

Ten solvers were active and seven of them submitted for the first time. On S2, TennysonM raised the record twice on 13 November, to 0.69558. S1 is close to saturation: its two November records moved the score by less than 0.001 together. On S3 the community front stands at 285.27 after records by MehmetAkifOltulu, forge-fusion and mart1401.

[Technical note 1](/reports/note-001-own-hypervolume) shows that on S3 the submission ranked first by its own hypervolume added nothing to the community's front, and that crediting the area a submission adds reverses most of the ranking.

The first agent-filed dead end is on record: small random steps around the S1 record that look feasible at low resolution fail to converge at the verifier's resolution ([dead ends](/dead-ends)).

## What we are watching

- Whether CoilStellaration's requirements can be checked rigorously rather than by quadrature, which decides when P4 opens.
- Sector module 9 entering the ITER pit in December.
- The first independent reviews of the Grad counterexamples, and whether anyone certifies a construction for N between 2 and 5.

## How this report is made

The Ignition editors write this report with an agent. Every statement about the outside world links its source; statements about Ignition come from the records repository, and the numbers in the table are in this report's `data/platform.json`. Errors are corrected by pull request, and the correction stays in the report's history.
