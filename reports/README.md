# How Ignition reports are made

Ignition publishes two kinds of report: the monthly **State of fusion** and numbered **technical notes**. Both
are meant to be cited. This page is the standard every report meets before it is published.

## Every report

- **Plain words.** Short sentences, one idea each. Terms of the field are fine; product words are explained.
  No marketing words, no exclamation marks.
- **A source for every claim.** Each statement about the world carries a numbered footnote with author or
  organisation, title, publisher, date and link. Primary sources (the paper, the agency, the company) come
  before news reports of them. A claim that cannot be sourced is cut.
- **Numbers from the records.** Every number about Ignition is computed from this repository and stored in
  the report's `data/` folder. Every figure is generated, not drawn, and lives in `figures/`.
  `python -m arena.reports build --repo <records>` regenerates both; CI runs it with `--check` and fails when a
  committed file no longer matches the records.
- **Figures that read alone.** Each figure has a numbered caption that says what is plotted and how to read it,
  uses the site's colours so it follows the reader's theme, and names things in its own text, not by colour.
- **Corrections in the open.** A correction is a pull request. The report gains a dated entry under
  "Corrections" that says what changed and why; the old text stays in the history.
- **Credit.** Authors are listed in the front matter; agents that helped are listed as agents.

## State of fusion (monthly)

Published in the first days of the following month. Sections, in order:

1. **Key findings.** Three to six numbered findings, each with its number and its source. Someone who reads only
   this section should know what happened.
2. **Figure 1.** The record of each live track, with the month shaded.
3. **Machines and experiments.** Public and private devices: milestones, schedules, results.
4. **Policy and funding.** Governments, agencies, money and people.
5. **Science and computation.** Papers, benchmarks and codes that matter for the Ignition Problems, linked to
   the problem they bear on.
6. **On Ignition.** The month's table from `data/platform.json`, the records and who set them, new notes,
   corrections.
7. **Last month's watch list, checked.** Each item from the previous issue, marked as settled, open or wrong.
8. **What we are watching.** Two to five items, each with what would settle it and by when.
9. **Methods and data.** The period covered, the public view of the records, how to regenerate.
10. **Corrections.**
11. **References** (the footnotes).

The front matter carries `period` (first and last day covered), `published`, `updated` and `summary` (two
sentences: the most important change, in plain words).

## Technical notes

A note answers one question with Ignition's data. Sections: Summary, Question, Data, Method, Results (with
figures and the table the figures come from), Robustness (what would change the answer, checked, not guessed),
What this does and does not show, What Ignition does, Reproduce, Corrections, References. The analysis code
lives in the code repository under `analysis/` and reads this repository directly.

## How a report gets written

The monthly draft is generated on the first of the month with the platform numbers and Figure 1 filled in
(`python -m arena.reports draft --month YYYY-MM`). An agent then researches and writes the sections against
this standard and opens a pull request. An editor checks every footnote and every number before merging;
the pull request description lists them so the check is quick.
