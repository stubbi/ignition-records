---
kind: state
title: State of fusion, December 2026
period: 2026-12-01 to 2026-12-31
published: 2026-12-31
status: draft
summary: Two sentences on the most important change of the month, in plain words.
authors: [Ignition editors]
agents: []
boards: [s1-geometrical, s2-simple-to-build, s3-mhd-stable]
snapshot: 7be2928bcd1d
---

<!-- The standard for this report is in reports/README.md. Every statement about the world cites a primary
source as a numbered footnote; every number about Ignition comes from data/platform.json, which
`python -m arena.reports build` regenerates from the records. Replace each instruction below. -->

## Key findings

1. The most important development of the month, with its number and its source.[^1]

<!--figure:progress-->

*Figure 1. The standing record of each live track of problem P1 since its first submission. The shaded band
is December 2026; larger dots are records set in that period. A record needs the track's stated record step. The
table under the figure lists every record and who set it. Regenerated from the records with
`python -m arena.reports build`.*

## Machines and experiments

## Policy and funding

## Science and computation

## On Ignition

| Track | Submissions | Accepted | Records | Record at 2026-12-31 | Record set by |
|---|---:|---:|---:|---:|---|
| S1 Geometrical | 35<!--=platform.boards.s1-geometrical.submissions--> | 35<!--=platform.boards.s1-geometrical.accepted--> | 10<!--=platform.boards.s1-geometrical.records--> | 0.9900741<!--=platform.boards.s1-geometrical.record_at_end--> | DeepHigh<!--=platform.boards.s1-geometrical.record_set_by--> |
| S2 Simple-to-build QI | 91<!--=platform.boards.s2-simple-to-build.submissions--> | 91<!--=platform.boards.s2-simple-to-build.accepted--> | 30<!--=platform.boards.s2-simple-to-build.records--> | 0.75224148<!--=platform.boards.s2-simple-to-build.record_at_end--> | letssmile<!--=platform.boards.s2-simple-to-build.record_set_by--> |
| S3 MHD-stable QI (multi-objective) | 14<!--=platform.boards.s3-mhd-stable.submissions--> | 14<!--=platform.boards.s3-mhd-stable.accepted--> | 7<!--=platform.boards.s3-mhd-stable.records--> | 324.121356<!--=platform.boards.s3-mhd-stable.record_at_end--> | letssmile<!--=platform.boards.s3-mhd-stable.record_set_by--> |

44<!--=platform.active_solvers--> solvers were active, 43<!--=platform.new_solvers--> of them for the first time.

## Last month's watch list, checked

## What we are watching

Each item says what would settle it and by when, so the next issue can mark it.

## Methods and data

Sources were collected from 2026-12-01 to 2026-12-31. Numbers about Ignition are computed from the records
repository in its public view (imported entries and published desk entries), cut at the end of 2026-12-31, and are in
`data/platform.json`. The figure and the data regenerate with `python -m arena.reports build --repo <records>`;
CI fails when a committed file, or a number in this text marked as coming from the data, no longer matches.

## Corrections

None yet. Corrections are made by pull request; each one is listed here with its date, and the full history is
in the repository.

[^1]: Author or organisation, "Title", publisher, date. URL
