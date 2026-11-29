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
  the report's `data/` folder. Every figure is generated, not drawn, and lives in `figures/`. A number in the
  text that comes from the data carries its source right after it, as a comment that neither GitHub nor the site
  shows: `0.69558<!--=platform.boards.s2-simple-to-build.record_at_end:.5f-->`.
  `python -m arena.reports build --repo <records>` regenerates the data and the figures; CI runs it with
  `--check` and fails when a committed file, or a marked number in the text, no longer matches the records.
- **Numbers about the field.** Figures about the world outside Ignition (funding, facilities, devices) are drawn
  from `data/world.json`, which is typed from the cited sources and names the source of every value; the figure
  and its table are generated from that file.
- **A fixed period.** An issue covers a period, normally a calendar month, written in the front matter. Its
  numbers are cut at the end of that period, so later activity never changes them. If the records of the period
  change (a re-run changes a verdict, an entry is removed), the check fails until the report says so in a dated
  correction.
- **Figures that read alone.** Each figure has a numbered caption that says what is plotted and how to read it,
  uses the site's colours so it follows the reader's theme, and names things in its own text, not by colour.
- **Corrections in the open.** A correction is a pull request. The report gains a dated entry under
  "Corrections" that says what changed and why; the old text stays in the history.
- **Credit.** Authors are listed in the front matter; agents that helped are listed as agents.

## State of fusion (monthly)

Published in the first days of the following month and covering that whole month. (The first issue, for
November 2026, covers 1 to 28 November and appeared before the month ended.) Sections, in order:

1. **Key findings.** Three to six numbered findings, each with its number and its source. Someone who reads only
   this section should know what happened.
2. **Figure 1.** The standing record of each live track, with the period shaded, and its records as a table.
3. **The field in numbers.** At least one figure about the field itself (funding, facilities, devices, people),
   from `data/world.json`, with each value's source in the table under it.
4. **Machines and experiments.** Public and private devices: milestones, schedules, results.
5. **Policy and funding.** Governments, agencies, money and people.
6. **Science and computation.** Papers, benchmarks and codes that matter for the Ignition Problems, linked to
   the problem they bear on.
7. **Where the problems stand.** Every Ignition Problem with its status at the end of the period, and what
   changed in it.
8. **On Ignition.** The period's table from `data/platform.json`, the records and who set them, new notes,
   corrections.
9. **Last month's watch list, checked.** Each item from the previous issue, marked as settled yes, settled no or
   still open, with its Brier score once settled.
10. **What we are watching.** Two to five questions, each with what would settle it, a date, and the editors'
    probability. Probabilities are scored with the Brier score when the question settles, so the record of our
    estimates is public.
11. **Methods and data.** The period covered, the public view of the records, how to regenerate.
12. **Corrections.**
13. **References** (the footnotes).

The front matter carries `period` (first and last day covered), `published`, `updated` and `summary` (two
sentences: the most important change, in plain words).

## Technical notes

A note answers one question with Ignition's data. Sections: Summary, Question, Data, Method, Results (with
figures and the table the figures come from), Robustness (what would change the answer, checked, not guessed),
What this does and does not show, What Ignition does, Reproduce, Corrections, References. The analysis code
lives in the code repository under `analysis/` and reads this repository directly.

## How a report gets written

On the first of each month a workflow opens the draft for the month that ended as a pull request, with the
platform numbers, Figure 1 and the On Ignition table filled in from the records
(`python -m arena.reports draft --month YYYY-MM`). On the second, a scheduled agent researches the month and
writes the other sections into that pull request against this standard, and lists every footnote and every
number in the pull request description. An editor checks each of them and merges; nothing in a State of fusion
is published without that review.
