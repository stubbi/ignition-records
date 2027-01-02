---
kind: state
title: State of fusion, December 2026
period: 2026-11-29 to 2026-12-31
published: 2027-01-02
updated: 2027-01-02
status: draft
summary: Three preprints claim to prove that a plasma equilibrium that is exactly quasisymmetric in its whole volume must be axisymmetric, which would answer problem P12 with no. The EU presented its first fusion strategy, Japan passed a law to promote fusion, and a Chinese company reported a tokamak discharge of five and a half hours.
authors: [Ignition editors]
agents: [claude-opus-5-5]
boards: [s1-geometrical, s2-simple-to-build, s3-mhd-stable]
snapshot: 7be2928bcd1d
---

This issue covers 29 November to 31 December 2026. The November issue ended on 28 November, so its last two days are here. From January, each issue covers one calendar month.

## Key findings

1. Three preprints posted between 14 and 23 December claim to prove that a magnetohydrostatic equilibrium that is exactly quasisymmetric in its whole volume must be axisymmetric. This is the question of [problem P12](/problems/P12). Two of them come with Lean code. None has been reviewed, and none is checked against P12's statement.[^zhang][^li][^rudolph]
2. The European Commission presented its first fusion strategy on 2 December.[^eudate] It names 2034 as the year by which a framework for commercial fusion plants should be in place, and it plans two pilot facilities. By the Commission's count, European companies raised 9<!--=world.series.capital_share.points[label=Europe].value:g--> percent of private fusion capital from 2009 to 2026, and US companies 75<!--=world.series.capital_share.points[label=United States].value:g--> percent (Figure 2).[^eu][^nei]
3. Japan passed a law to promote the research, development and use of fusion energy on 11 December, by 227 votes to 15 in the House of Councillors.[^sangiin][^nhk]
4. Energy Singularity reported a discharge of 19,835 seconds in its HH70 tokamak on 11 December, longer than the 18,974 seconds that Japan's TRIAM-1M held in 2003. These are the company's figures, and no paper has been published on them.[^es][^pandaily]
5. On Ignition, 142<!--=platform.accepted--> accepted submissions from 45<!--=platform.active_solvers--> solvers set 47<!--=platform.records--> records; 44<!--=platform.new_solvers--> of the solvers were new. The S2 record rose from 0.696<!--=platform.boards.s2-simple-to-build.record_at_start:.3f--> to 0.752<!--=platform.boards.s2-simple-to-build.record_at_end:.3f-->, and the S3 community front from 285.27<!--=platform.boards.s3-mhd-stable.record_at_start:.2f--> to 324.12<!--=platform.boards.s3-mhd-stable.record_at_end:.2f-->.

<!--figure:progress-->

*Figure 1. The standing record of each live track of problem P1 since its first submission. The shaded band is 29 November to 31 December 2026; larger dots are records set in it. The table under the figure lists every record, when it was set and by whom. Regenerated from the records with `python -m arena.reports build`.*

## The field in numbers

There are two counts of private fusion money, and they differ because they count different things. The Commission's fusion strategy counts 11.54 billion euros of private capital that fusion companies raised from 2009 to 2026. US companies raised 75<!--=world.series.capital_share.points[label=United States].value:g--> percent of it, and European companies 9<!--=world.series.capital_share.points[label=Europe].value:g--> percent, or 1.04 billion euros.[^nei] The Fusion Industry Association counts 14.24<!--=world.series.funding.points[label=2026].value:g--> billion dollars in total by July 2026, and it includes public grants to the companies.[^fia26] The association publishes its survey each July, so this number did not change in the period.

<!--figure:world-->

*Figure 2. First panel: the share of private capital raised by fusion companies from 2009 to 2026 that went to companies in the United States and in Europe, as the European Commission's strategy gives it. Second panel: total funding of the private fusion companies that the Fusion Industry Association surveys, as each July report gives it, including public grants. The table under the figure gives each number and its source.*

## Machines and experiments

**Energy Singularity.** The Shanghai company reported two long discharges in HH70, a tokamak whose magnets are all high-temperature superconductors. On 8 December it announced a run of 11,339 seconds, with an electron temperature of 0.9 keV, about 10 million degrees.[^es][^xeno] On 11 December it reported 19,835 seconds, about five and a half hours, with a plasma current of 18.7 kA. The company says this passes the 18,974 seconds that TRIAM-1M in Japan reached in 2003.[^pandaily] The numbers come from the company. We found no paper and no independent measurement by the end of the month.[^shub]

**Zap Energy** says it met two milestones of the US Department of Energy's Milestone-Based Fusion Development Program. Its FuZE-Q device held plasma columns stable for more than 15 microseconds. FuZE-3 compressed plasma to a peak pressure of 2.4 gigapascals, with electron temperatures above 1 keV at that peak.[^zap]

**Realta Fusion** reported average ion energies above 2 keV, more than 23 million degrees, in the WHAM magnetic mirror. The Department of Energy reviewed the data and certified the result as a milestone of the same programme.[^realta]

**Inertia Enterprises** and Lawrence Livermore National Laboratory completed a design review on 3 December. It covered a diode-pumped laser beamline for Thunderwall, a prototype due in 2029. The design aims at 10 kJ per pulse at 351 nm, 10 pulses per second and 10 percent wall-plug efficiency. None of these numbers has been shown yet.[^inertia]

**NovaFusionX**, also in Shanghai, reported first plasma in Nova-1, a field-reversed configuration device. The company aims at 100 million degrees in 2027, and at net energy gain in deuterium-tritium equivalent terms in 2029.[^nova]

**Xcimer Energy** and the Platte River Power Authority signed a memorandum of understanding. They will study a laser fusion plant at the Rawhide Energy Station near Fort Collins, Colorado.[^xcimer] Xcimer's goal for this pilot plant is 400 MW by 2035.[^xcimer2]

## Policy and funding

**European Union.** On 2 December the Commission presented its first fusion strategy.[^eudate] It names 2034 as the year by which a framework for commercial fusion should be in place.[^eu] It plans to propose a risk-based legal framework for fusion before 2030. Member states are to pay for and build two pilot facilities, one for magnetic and one for inertial confinement. Engineering designs are due by 2028, construction is to start in 2029, and operation in the early 2030s. The sites are to be chosen by the end of 2027.[^euans] A public-private partnership has 150 million euros until 2027, 77 million of it from the Euratom programme. A European Innovation Council challenge adds 40 million euros.[^nei]

**Japan.** On 11 December the House of Councillors passed a bill on the promotion of research, development and use of fusion energy, by 227 votes to 15. It became law the same day.[^sangiin][^nhk]

**TAE Technologies.** Shareholders of Trump Media & Technology Group voted on 14 December to approve its merger with TAE. About 98.8 percent of the votes cast supported the two proposals the merger needed: to amend the articles of incorporation and to issue shares to TAE's stockholders.[^tae] The merger closed on 16 December. TAE is now a wholly owned subsidiary of the listed company.[^tae][^tae2]

**SHINE Technologies** raised more than 300 million dollars in Series F equity and credit, which brings its total to more than 1.3 billion dollars. The company supplies radioisotopes and tests aerospace and defence components today. It says the money will speed up its fusion technology.[^shine]

**United Kingdom.** The South Yorkshire Mayoral Combined Authority gave the UK Atomic Energy Authority 5 million pounds for two test rigs in Rotherham. HALO is a 125 kW continuous-wave laser that tests materials under high heat flux. FORT tests robots for remote maintenance.[^ukaea]

## Science and computation

**Can a plasma be exactly quasisymmetric in a volume? ([P12](/problems/P12))** In 1991 Garren and Boozer found that the near-axis equations for exact quasisymmetry become overdetermined at third order.[^gb] This led to the conjecture that an exactly quasisymmetric equilibrium must be axisymmetric.[^zhang] In December three preprints claimed a proof.

- Zhang (14 December) gives a proof for smooth equilibria with a field that never vanishes and nested flux surfaces around one magnetic axis. He uses the definition of quasisymmetry of Burby, Kallinikos and MacKay, and includes force-free fields. The paper is 279 pages long. Exact computer certificates check a finite list of algebraic facts.[^zhang]
- Li (16 December) gives a proof for strong quasisymmetry, with a non-degenerate magnetic axis. The main theorem is proved in Lean 4 with only the standard axioms. The author writes that the match between the formal hypotheses and the mathematical ones needs separate checking. Codex helped with the proofs.[^li]
- Rudolph (23 December) gives an overview of a proof that defines quasisymmetry on each flux surface with Boozer angles, as P12 does. The Lean code is public. He writes that the proofs and the Lean code were written by AI. He also writes: "I have not personally checked the complete proof."[^rudolph]

Earlier, on 2 December, Dai, Zhang and Wu gave proofs of local obstructions near a circular axis, with Lean 4 code.[^dai] If any of the three proofs holds for P12's assumptions, the answer to P12 is no. P12 counts as settled when a Lean proof is checked against its audited statement core, and that core is not written yet. For designers, the result concerns exact symmetry only. Li notes that it gives no lower bound on how far from symmetry a design must be.[^li]

**Coils ([P4](/problems/P4), and track S2 of [P1](/problems/P1)).** Gil and Kaptanoglu released XCoil, a coil optimiser for graphics and tensor processors. One optimisation at fixed weights takes tens of milliseconds, about a thousand times faster than existing codes on comparable hardware. They computed 2.04 million coil sets for 193,348 stellarators from the QUASR and ConStellaration datasets. A model trained on these then predicted 128 million coil sets for 25.7 million new vacuum stellarators.[^xcoil] In a second paper, they find that the plasma boundary largely predicts the field error and the shape complexity of its coils. More quasisymmetric designs are much more sensitive to coil errors.[^predet] Pavone, Kwak and Warmer computed coils for the quasi-isodynamic boundaries of ConStellaration. The clearances that coils reach depend mainly on three things: the peak curvature of the boundary, the geodesic torsion of its field lines and the magnetic-gradient scale length. The three are strongly correlated. When one other quantity is held fixed, only the peak curvature keeps more than half of its effect.[^pavone] Track S2 scores the magnetic-gradient scale length as its stand-in for simple coils, so this paper bears directly on how well the S2 score predicts coils that can be built.

**The L-H transition ([P6](/problems/P6)).** De Lucca and colleagues at EPFL derived scaling laws for the heating power that a tokamak needs to enter high-confinement mode. The laws come from two-fluid turbulence simulations and a quasilinear calculation, and they match or beat the existing empirical fits.[^lh] By these laws, ITER needs at least 43 MW against the 73 MW planned, and SPARC about 26 MW against the 25 MW planned.[^lhans] An operating scenario in high-confinement mode has to exceed this threshold, so a physical model of it bears on P6's checker.

**Equilibria with more field periods ([P11](/problems/P11)).** Issan, José, Landreman, Citrin and Tracey revised their paper on 4 December. It gives closed-form equilibria with non-constant pressure for any number of field periods. The rotational transform is 0, or ±N for three or more periods.[^issan2] P11 still lists three, four and five field periods as unsolved. A correction to the November issue, open for review, discusses whether these equilibria meet P11's statement.

## Where the problems stand

Status says how far a problem is from accepting submissions. The changes listed all date from 29 November; no statement changed after that day.

| Problem | Status on 31 December | What changed in the period |
|---|---|---|
| [P1. A quasi-isodynamic plasma boundary](/problems/P1) | Accepting submissions on tracks S1, S2 and S3. Statement 1.1; checker pinned. | Version 1.1 defines every quantity as the verifier computes it and adds track S4, stable at reactor pressure, as a draft. Scoring did not change. |
| [P2. Alpha-particle confinement](/problems/P2) | Statement in progress (draft 0.9). Checker chosen, not pinned. | None |
| [P3. Turbulent heat transport](/problems/P3) | Statement in progress (draft 0.5). No checker chosen. | None |
| [P4. Coils for a target plasma](/problems/P4) | Statement in progress (draft 0.9). Checker being built. | None |
| [P5. Power exhaust](/problems/P5) | Statement in progress (draft 0.5). No checker chosen. | None |
| [P6. An operating scenario](/problems/P6) | Statement in progress (draft 0.9). Checker chosen, not pinned. | None |
| [P7. Plasma prediction](/problems/P7) | Statement in progress (draft 1.1). Checker chosen, not pinned. | Back to a draft. Version 1.0 did not fix the benchmark version, its code, its data, its test split or the scoring. It also asked for disruption forecasts, which no TokaMark task scores. The title no longer names disruptions. |
| [P8. Tritium self-sufficiency](/problems/P8) | Statement in progress (draft 0.9). Checker chosen, not pinned. | None |
| [P9. Materials under fusion neutrons](/problems/P9) | Statement in progress (not written yet). No checker chosen. | None |
| [P10. The cost of electricity](/problems/P10) | Statement in progress (draft 0.9). No checker chosen; the candidate is PROCESS. | None |
| [P11. Grad's conjecture at stellarator periods](/problems/P11) | Statement released (1.1). Checker being built. | Version 1.1 records two field periods as answered by construction, not yet certified. |
| [P12. Quasisymmetry in a volume](/problems/P12) | Statement released (1.1). Checker chosen, not pinned. | Version 1.1 admits quasi-axisymmetry. Three preprints of December claim the answer is no; none is checked against the statement core. |

## On Ignition

Problem P1 has three live tracks that continue the ConStellaration benchmark. Almost all entries of the period came from the public Hugging Face board and are mirrored into the records repository. The rest arrived as pull requests to the records repository. One of those was a test of the pipeline, made by an agent and labelled as a test.

| Track | Submissions | Accepted | Records | Record on 28 November | Record on 31 December | Record set by |
|---|---:|---:|---:|---:|---:|---|
| [S1, geometrical](/board/s1-geometrical) | 35<!--=platform.boards.s1-geometrical.submissions--> | 35<!--=platform.boards.s1-geometrical.accepted--> | 10<!--=platform.boards.s1-geometrical.records--> | 0.98078<!--=platform.boards.s1-geometrical.record_at_start:.5f--> | 0.99007<!--=platform.boards.s1-geometrical.record_at_end:.5f--> | DeepHigh<!--=platform.boards.s1-geometrical.record_set_by--> |
| [S2, simple to build](/board/s2-simple-to-build) | 93<!--=platform.boards.s2-simple-to-build.submissions--> | 93<!--=platform.boards.s2-simple-to-build.accepted--> | 30<!--=platform.boards.s2-simple-to-build.records--> | 0.69558<!--=platform.boards.s2-simple-to-build.record_at_start:.5f--> | 0.75224<!--=platform.boards.s2-simple-to-build.record_at_end:.5f--> | letssmile<!--=platform.boards.s2-simple-to-build.record_set_by--> |
| [S3, MHD-stable trade-off](/board/s3-mhd-stable) | 14<!--=platform.boards.s3-mhd-stable.submissions--> | 14<!--=platform.boards.s3-mhd-stable.accepted--> | 7<!--=platform.boards.s3-mhd-stable.records--> | 285.27<!--=platform.boards.s3-mhd-stable.record_at_start:.2f--> | 324.12<!--=platform.boards.s3-mhd-stable.record_at_end:.2f--> | letssmile<!--=platform.boards.s3-mhd-stable.record_set_by--> |

"Record set by" names whoever last raised the standing record. On S3 the record is the hypervolume of the community front, the area that all accepted sets together dominate, so the solver named last raised it; it is not the area of their own set.

The period had 142<!--=platform.submissions--> submissions from 45<!--=platform.active_solvers--> solvers, and 44<!--=platform.new_solvers--> of the solvers submitted for the first time. The verifier accepted 142<!--=platform.accepted--> and rejected 0<!--=platform.rejected-->. Together they set 47<!--=platform.records--> records. The first two weeks were quiet. The first record of the period came on 15 December, and the busiest day was 19 December.

On S2, more than half of the records fell on 19 December. The largest step came last. On 27 December letssmile raised the record from 0.72674<!--=records.s2-simple-to-build[submission=hf-c7c9acfa0e49].value:.5f--> to 0.75224<!--=records.s2-simple-to-build[submission=hf-f16df02b355a].value:.5f-->. The smallest step went from 0.72381968<!--=records.s2-simple-to-build[submission=hf-3c0e2c8b53d4].value--> to 0.72382007<!--=records.s2-simple-to-build[submission=hf-1db0859fcdbe].value-->, on 24 December. A record needs only to beat the standing value; the record step is 0<!--=platform.boards.s2-simple-to-build.record_step:g-->.

On S3, two entries of 27 December added most of the growth of the front. DeepHigh's raised it to 302.56<!--=records.s3-mhd-stable[submission=hf-d8a805d18fcd].value:.2f-->, and letssmile's to 324.12<!--=records.s3-mhd-stable[submission=hf-6719e0da0ef9].value:.2f-->. On S1, DeepHigh's entry of 28 December was the first record above 0.99, at 0.99007<!--=records.s1-geometrical[submission=hf-bcc7f3789e31].value:.5f-->.

The [library](/library) gained 359<!--=platform.library_added.paper--> papers and 24<!--=platform.library_added.news--> news items, all from daily collection.

No technical note was published in the period. Drafts of [technical note 2](https://github.com/stubbi/ignition-records/pull/11), on how the S2 score changes with solver resolution, and [technical note 3](https://github.com/stubbi/ignition-records/pull/10), on the S2 objective against published coil sets, are open for review. On 29 November the November issue was corrected three times and [technical note 1](/reports/note-001-own-hypervolume) once; each lists its changes. A further [correction to the November issue](https://github.com/stubbi/ignition-records/pull/7) is open for review.

## Last month's watch list, checked

An item that is still open is checked again in each issue until it settles. No item settled in the period, so there is no Brier score yet.

| Question | By | Our estimate | Status on 31 December | Brier score |
|---|---|---:|---|---:|
| Does any method meet all four CoilStellaration requirements strictly in more than 10 percent of fixed-shape cases?[^coil] | 31 May 2027 | 35% | Still open. No new result on the benchmark. XCoil compares its coil sets with CoilStellaration's but does not report the benchmark score.[^xcoil] | - |
| Does anyone certify a counterexample to Grad's conjecture for two to five field periods, settling part of [P11](/problems/P11)? | 30 November 2027 | 10% | Still open. We found no Lean certificate for two to five field periods. | - |
| Does Commonwealth Fusion Systems still give 2027 for SPARC's first plasma at its next public schedule update? | 28 February 2027 | 75% | Still open. We found no schedule update from the company in the period. | - |

## What we are watching

Each item says what would settle it and by when. The probability is the editors' estimate when this issue went out; when an item settles we score it with the Brier score.

| Question | Settled by | By | Our estimate |
|---|---|---|---:|
| Is at least one of the three December proofs that exact quasisymmetry forces axisymmetry (Zhang, Li, Rudolph) accepted by a peer-reviewed journal? | A journal's record of acceptance or publication | 31 December 2027 | 35% |
| Does Energy Singularity, or a group using its data, publish measurements of an HH70 discharge longer than 10,000 seconds? | A peer-reviewed paper or a preprint with the measured signals | 30 June 2027 | 30% |
| Does the European Commission name the sites of both EU fusion pilot facilities? | A Commission announcement that names both sites | 31 December 2027 | 30% |

## Methods and data

This issue covers 29 November to 31 December 2026, and its sources were collected for the same days. Every statement about the world cites a primary source where we could read one, and a news report of it otherwise. Numbers about Ignition are computed from the records repository in its public view (imported entries and entries their authors published), cut at the end of 31 December, and are in `data/platform.json` and `data/records.json`. The numbers about the field in Figure 2 are typed from the cited sources into `data/world.json`, and the figure is drawn from that file. Both figures and the computed data regenerate with `python -m arena.reports build --repo <records>`. CI runs it with `--check` and fails when a computed file, or a number in this text marked as coming from the data, no longer matches the records.

## Corrections

None yet. Corrections are made by pull request; each one is listed here with its date, and the full history is in the repository.

[^zhang]: G. Zhang, "Exactly quasisymmetric magnetohydrostatic equilibria are axisymmetric", arXiv:2612.23286, 14 December 2026. https://arxiv.org/abs/2612.23286
[^li]: Li Hengyu, "Quasisymmetry Rigidity Theorem: From strong quasisymmetry to axisymmetry in toroidal magnetohydrostatic equilibria", arXiv:2612.27180, 16 December 2026. https://arxiv.org/abs/2612.27180
[^rudolph]: F. Rudolph, "Quasisymmetric MHD equilibria with nested flux surfaces are axisymmetric", arXiv:2612.38852, 23 December 2026. https://arxiv.org/abs/2612.38852
[^dai]: X. Dai, H. Zhang and T. Wu, "Local Nonlinear Rigidity of Quasi-Axisymmetric Magnetohydrostatic Equilibria Near a Circular Axis", arXiv:2612.03976, 2 December 2026, revised 20 December 2026. https://arxiv.org/abs/2612.03976
[^gb]: D. A. Garren and A. H. Boozer, "Existence of quasihelically symmetric stellarators", Physics of Fluids B 3, 2822, 1991. https://doi.org/10.1063/1.859916
[^eu]: European Commission, "European Union strategy for fusion energy leadership", as reported by World Nuclear News, "EU launches fusion energy strategy", 4 December 2026. https://www.world-nuclear-news.org/articles/eu-launches-fusion-energy-strategy
[^eudate]: European Commission, questions and answers on the EU fusion strategy (QANDA/26/2600), 2 December 2026, as summarised by Lovguiden, "EU's first fusion strategy: framework for commercial fusion power plants by 2034", 2 December 2026. https://www.lovguiden.dk/en/det-offentlige/europa-kommissionen-press-corner/2026-12-02-eus-first-fusion-strategy-framework-for-commercial-fusion-power-plants-by-2034
[^nei]: Nuclear Engineering International, "Brussels sets roadmap for fusion", on the Commission's fusion strategy, COM(2026) 1170, 8 December 2026. https://www.neimagazine.com/news/brussels-sets-roadmap-for-fusion/
[^euans]: American Nuclear Society, Nuclear Newswire, "EC plans fusion framework, calls for new test facilities", 3 December 2026. https://www.ans.org/news/article-8633/ec-plans-fusion-framework-calls-for-new-test-facilities/
[^sangiin]: House of Councillors of Japan, plenary vote on the bill on the promotion of research, development and use of fusion energy (フュージョンエネルギーの研究開発及び利用の推進に関する法律案), 222nd session, 11 December 2026. https://www.sangiin.go.jp/japanese/touhyoulist/222/222-1211-v001.htm
[^nhk]: NHK, "「フュージョンエネルギー推進法」が成立" (The Fusion Energy Promotion Act is enacted), 11 December 2026. https://news.web.nhk/newsweb/na/nd-20261211de90260
[^es]: Energy Singularity, news: "HH70 Achieves Steady-State Plasma Operation at 10 Million Degrees Celsius for More Than 10,000 Seconds", 8 December 2026, and "HH70 Sets New World Record for Longest Tokamak Discharge", 11 December 2026. https://energysingularity.cn/en/news.php
[^pandaily]: Pandaily, "Energy Singularity's HH70 Sustains Plasma for 19,835 Seconds, Passing a 23-Year Record", 12 December 2026. https://pandaily.com/energy-singularity-hh70-19835-second-plasma-run-record
[^xeno]: XenoSpectrum, "Chinese Fusion Startup Energy Singularity Sustains 10-Million-Degree Plasma for Over 3 Hours, About 8.5 Times Its Previous Record", 9 December 2026. https://xenospectrum.com/en/energy-singularity-hh70-11339-seconds-plasma/
[^shub]: E. Gent, SingularityHub, "Chinese Fusion Startup Breaks 23-Year-Old Record for Longest Plasma Run", 21 December 2026. https://singularityhub.com/2026/12/21/chinese-fusion-startup-breaks-23-year-old-record-for-longest-plasma-run/
[^zap]: American Nuclear Society, Nuclear Newswire, "Zap reaches DOE milestones for plasma pressure and stability", 4 December 2026. https://www.ans.org/news/article-8636/zap-reaches-doe-milestones-for-plasma-pressure-and-stability/
[^realta]: American Nuclear Society, Nuclear Newswire, "WHAM reaches ion energies greater than 2 keV", 11 December 2026. https://www.ans.org/news/2026-12-11/article-8656/wham-reaches-ion-energies-greater-than-2-kev/
[^inertia]: American Nuclear Society, Nuclear Newswire, "Inertia-LLNL fusion partnership reports progress on design", 9 December 2026. https://www.ans.org/news/article-8647/inertiallnl-fusion-partnership-reports-progress-on-design/
[^nova]: Zhou Wenting, China Daily, "Shanghai fusion firm gets closer to powering AI computing centers", 29 December 2026. https://www.chinadaily.com.cn/a/202612/29/WS6b337ba1e4b03ebf851a507a.html
[^xcimer]: World Nuclear News, "Colorado utility considers deploying Xcimer fusion plant", 18 December 2026. https://www.world-nuclear-news.org/articles/colorado-utility-considers-deploying-xcimer-fusion-plant
[^xcimer2]: American Nuclear Society, Nuclear Newswire, "Xcimer explores pilot plant siting with Colorado utility", 21 December 2026. https://www.ans.org/news/article-8679/xcimer-explores-pilot-plant-siting-with-colorado-utility/
[^tae]: Trump Media & Technology Group, "Trump Media & Technology Group Shareholders Approve the Proposed Merger with TAE Technologies", press release filed with the US Securities and Exchange Commission, 14 December 2026. https://www.sec.gov/Archives/edgar/data/0001849635/000143774926039730/ex_1057909.htm
[^tae2]: Trump Media & Technology Group, "Trump Media & Technology Group and TAE Technologies Close Merger", GlobeNewswire, 16 December 2026, republished by Finviz. https://finviz.com/news/434416/trump-media-technology-group-and-tae-technologies-close-merger
[^shine]: SHINE Technologies, "SHINE Raises More Than $300 Million From Leading Institutional Investors to Accelerate Commercial Fusion Technology", PR Newswire, 15 December 2026. https://morningstar.com/news/pr-newswire/20261215cg20421/shine-raises-more-than-300-million-from-leading-institutional-investors-to-accelerate-commercial-fusion-technology
[^ukaea]: UK Atomic Energy Authority, "£5 million fund to accelerate regional fusion engineering", GOV.UK, 8 December 2026. https://www.gov.uk/government/news/5-million-fund-to-accelerate-regional-fusion-engineering
[^xcoil]: P. F. Gil and A. A. Kaptanoglu, "XCoil: Stellarator coil optimization with thousand-fold speedups", arXiv:2612.20118, 12 December 2026. https://arxiv.org/abs/2612.20118
[^predet]: P. F. Gil and A. A. Kaptanoglu, "The ability to build vacuum stellarators is predetermined", arXiv:2612.20126, 12 December 2026. https://arxiv.org/abs/2612.20126
[^pavone]: A. Pavone, S. Kwak and F. Warmer, "How the geometry of a QI equilibrium sets coil feasibility: learnings from a dataset of filamentary coils", arXiv:2612.06939, 4 December 2026. https://arxiv.org/abs/2612.06939
[^lh]: B. De Lucca, P. Ricci, B. Labit, D. Mancini, L. N. Stenger and Z. Tecchiolli, "Theory for the power threshold of the L-H transition in tokamaks", Physical Review Letters 137, 2026, doi:10.1103/rw25-wy15; preprint arXiv:2605.00624. https://arxiv.org/abs/2605.00624
[^lhans]: American Nuclear Society, Nuclear Newswire, "Swiss researchers develop theory to explain L–H transition in tokamaks", 23 December 2026. https://www.ans.org/news/article-8694/swiss-researchers-develop-theory-to-explain-lh-transition-in-tokamaks/
[^issan2]: O. Issan, L. José, M. Landreman, J. Citrin and B. Tracey, "Non-axisymmetric MHD equilibria with an arbitrary number of field periods", arXiv:2611.07672, 5 November 2026, revised 4 December 2026. https://arxiv.org/abs/2611.07672
[^coil]: J.-H. Ewers, S. A. Cadena, N. Foppiani and A. Merlo, "CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation", arXiv:2611.12689, November 2026. https://arxiv.org/abs/2611.12689
[^fia26]: Fusion Industry Association, The global fusion industry in 2026, July 2026, as reported by World Nuclear News, "Fusion industry raised USD4.5 billion in past year, report says", 14 July 2026. https://world-nuclear-news.org/articles/fusion-industry-raised-usd45-billion-over-past-year-report-says
