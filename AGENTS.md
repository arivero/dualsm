# Agent instructions

# What counts as progress

User instructions of 26 November and 31 December 2026. The papers and lectures test proposed relations among gauge duality, flavour masses and generation number. Two outcomes move a line of research, in this order of value.

1. **An input is derived.** A quantity that a relation takes from a fit or by hand (a scale, a mixing, a Kähler coefficient, a choice of branch or vacuum) is computed from the dynamics, and one free choice disappears.
2. **A prediction is made and tested.** A mass relation or a number with no adjusted input is written down with its precision before the comparison, and is then compared with a held-out measurement. Agreement and disagreement both count. State how many relations were tried.

Checks, restatements, results in a simplified model, findings that a coefficient is free and eliminated candidates are support. They are recorded with the same care, and the README novelty table says that the line stands where it was.

A numerical coincidence carries weight through a structure that hosts it and a second consequence of that structure, more than through its precision. For each relation, name the hosting structure, derive a second consequence and test it.

State conjectures, labelled as such, each with the simplest test that would refute it. After a negative result, add its row to the README section "Closed routes" and attempt the most promising escape in the same ticket. A model chosen so that the answer comes out is a scout. Say so in its first sentence and keep the computation in the actual theory as the open step. Search the literature for an existing result before deriving from first principles.

When a ticket closes, the closing comment classifies the exit as reached (an input derived or a prediction tested), narrowed (a candidate eliminated, the next one named) or blocked (the decisive computation remains and is stated as the next target), and the README states what research stays open. After three exits in a row on one line without a reached one, review which single computation would decide that line.

# Integration without pull requests

Integrate finished work directly on the repository's default branch as
set on GitHub (usually `main` or `master`; check with
`gh repo view --json defaultBranchRef`). Fast-forward when the history allows it, otherwise merge
locally, then push the default branch. Do not open pull requests. A side
branch is for work in progress only; merge it back as soon as the work
is complete and delete it afterwards. User instruction of 20 November 2026.

# Keeping papers/ small

1. Keep one source per document. Use Markdown and build PDFs with `scripts/build_pdf.sh`. For `313-MEV-SCALE.md` use `scripts/build_313_note.py`. Do not commit intermediate LaTeX. The four `papers/paper-*/paper.tex` files, `koide-reverse.tex` and the two notes in `top-neutrino-m2-m5/` are original TeX sources and stay.
2. Before opening a new note, look in the README table for the note that owns the result. If the new text replaces a statement, edit the old one in the same commit. If it only uses it, link it and do not repeat the proof.
3. Items of a finished plan that are still open go to an issue with their assumptions, numbers and what would close them.
4. If a deleted file holds one line worth keeping, save it in an issue and cite the issue in the commit message. If the line is dropped, quote it there. When in doubt, keep the file.
5. When a later note excludes, corrects or generalizes an earlier one, add a dated line with the link at the top of the earlier one.

# Negative results

6. The goal of a task is a construction, a derivation or a number. A closed route leaves the task open and does not count as a completed ticket or as progress in a report.
7. Give a closed route one row in the README section [Closed routes](README.md#closed-routes). Name the route, the calculation that closes it with its scope, and the commit and lines of the proof. It gets no note, verdict table or section of its own. A bound or no-go that a surviving result uses stays with that result.
8. A row needs a calculation. "Not found" and "not derived" are not rows. Widen an existing row before adding one, and delete a row when its hypothesis fails.
9. Do not open a ticket whose goal is to rule something out unless the owner asks for that test.
