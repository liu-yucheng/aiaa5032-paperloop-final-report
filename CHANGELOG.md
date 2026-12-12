# Changelog

- 📦 **Versioning**: semantic versioning on the `main` branch; each tag is a released report build.
  - 🧾 **Scope**: this file records what changed in the report source, not in the PaperLoop plugin.

## 🟢 v0.4.5

- 🧰 Build hygiene: the report now compiles with zero overfull boxes.
  - 📐 The level-one equation keeps its weight tuple on the same line with `\quad` instead of `\qquad`.
  - 📊 The innovation table narrows four columns by 0.1 to 0.3 cm, and the decision table by 0.9, 0.2,
    and 0.6 cm, so both full-width tables end inside the text block.
  - ➗ The arithmetic chain splits its final sum into two lines, because the one-line form ran 10.5 pt
    past the column.
  - 🪶 `\emergencystretch` is 2 em, which removes the last paragraph-level overflows without changing a
    word.
  - 📏 No text, number, or page changed: 30 pages, 8 of main content, 1 of references, 21 of appendices.

## 🟢 v0.4.4

- ✂️ The tracked copies of the local notes are removed from the index.
  - 🗂️ `AGENTS.md`, `CLAUDE.md`, and `__styles__/` left version control in `75a31a0`
    and are listed in `.gitignore`, so no later commit can re-add them.
  - 📁 The ignored files stay on disk in the author's checkout, because the harness and
    the style guides read them there; deleting them is a local choice, not a repository change.

## 🟢 v0.4.2

- 🙈 Local agent notes and style packs left the release tree.
  - ➕ `AGENTS.md`, `CLAUDE.md`, and `__styles__/` are listed in `.gitignore`.
  - ✂️ The three are untracked, so a clone carries the report and not the working notes;
    each file stays on disk in the author's checkout.

## 🟢 v0.4.1

- 🧷 The data-item table now sits with the appendix that indexes it, instead of rising above the Appendix U
  heading, where it read as part of Appendix T.

## 🟢 v0.4.0

- 📚 Every experiment number in the main content now comes from a cited data item, and Appendix U introduces each item.
  - ➕ Appendix U, "The Eleven Data Items", gives one table row and one short subsection to each archived workspace:
    the six-pass measurement, the Evaluator cohort, the independent replication, the longer schedule, the two
    no-plugin baselines, and the five early one-shot prototype runs. An item that supports no claim says so in the
    table and in its own subsection.
  - 🔗 Eleven bibliography entries replace the two ad-hoc records that used to stand for them. All eleven name the
    same course dataset release, and each names the runner, the date, and the folders that it archives.
  - 🎯 Section 5-A now cites the six-pass item for the main experiment and the cohort item for the supplementary
    Evaluator case, so a reader can tell which sentence rests on which record.
  - 🔤 The reference list sets flush left, so a long folder name no longer runs past the right margin.
  - 📏 30 pages: 8 of main content, 1 of references, 21 of appendices.

## 🟢 v0.3.1

- 📏 The main content now fits the eight-page limit of the course, with the references and the appendices outside it.
  - ➕ Section 3-B gives one paragraph to each subagent, with the same shape and nearly the same length: the stages
    it owns, what it must leave on disk, the four aspects that judge it, and its weight. One shared paragraph states
    the two prompt rules, so the five paragraphs stay comparable.
  - 🔀 The Evaluator material folded into the sections that use it. Section 5-C records what the stage returned over
    six sessions, and Appendix T holds its output contract, its one appended rule, the supplementary cohort, and the
    cohort figure and tables.
  - 🧹 Four figures moved from the main content to Appendix R, where the captions stay verbatim. The main text points
    to the appendix instead of printing the wall-clock spread, the session timeline, and the coverage grid.
  - 🧾 Duplicated sentences removed: the weight rationale now lives in 3-B only, and the eight-of-one denominator
    argument now lives in F2 only. The conclusion keeps three subsections, because the fourth restated Section 1-C.
  - 📉 The main content now holds 7,065 words including the abstract, and the layout changed more than the word
    count, because five figures left the flow and two duplicated sentences left the text.
- 📈 Build: twenty-nine pages, eight of main content, one of references, twenty of appendices; `pdflatex` twice,
  because the reference list is inline and a third pass changes nothing.

## 🟢 v0.3.0

- 🧪 The supplementary Evaluator cohort enters the report. (v0.3.1 moved it to Section 5-C.)
  - ➕ Section 5-B and Appendix T describe a separate six-session cohort: P5/P6 pre-tests, P3/P4 training,
    and P5/P6 post-tests, all read from the 0.24.5 measurement revision.
  - 📉 Level-two loss falls 0.8999 → 0.3878 on P5 and 0.8164 → 0.3547 on P6, while the artifact loss rises
    0.0033 → 0.0442 and 0.0457 → 0.0482.
  - 🖼️ A thirteenth figure, drawn by `make-figures.py`, with its numbers in `figure-data.json`.
- 🔧 Repairs to the existing text.
  - 🧮 The worked arithmetic now prints the recorded short-run terms: Runtime 0.4488 and Coder 0.4511, so
    both rows sum to the level-two loss of 0.3454 and 0.4047.
  - 🔗 The conclusion reads `section-idea`, and the duplicated contribution file is removed, so no source
    file is orphaned.
  - 🔢 One tool count in every section: eleven model-callable tools and eight slash commands.
  - 🧾 The four-task scorecard figure is labeled schematic, and the exploration claim is scoped to the main
    six-pass measurement.
- 📈 Build: thirty pages, ten of main content, one of references, nineteen of appendices; TeX Live 2026,
  pdfTeX 1.40.29, IEEEtran 1.8b. The reference list is inline, so the build runs `pdflatex` three times and
  no BibTeX pass.

## 🟢 v0.2.2

- 🧾 `.gitignore` no longer excludes PDF files.
  - 📄 The built report (`report.pdf`) is versioned, so a reader gets the delivered document without a build.
  - 🖼️ Every figure PDF is versioned beside the section that uses it: twelve data figures and fifteen
    appendix schematics.
  - 🙈 `preview/` and `figure-data/` stay ignored, because the figure script regenerates both.

## 🟢 v0.2.1

- ➕ One figure in every appendix, fifteen in total.
  - 🖼️ The corpus, the paper grid, the three dossiers, the scorecard, the arithmetic chain, the four
    innovation designs, the repair line, the release line, the decision table, the statement tree, the
    steering record, the provenance chain, and the handbook commands.
  - 📈 The report grows to 27 pages: 8 of main content and 18 of appendices.
- ✏️ Refreshed the documentation site for the new page counts and the new release.
- ✅ Build: 27 pages, 8 of main content and 18 of appendices; TeX Live 2026, pdfTeX 1.40.29,
  IEEEtran 1.8b.

## 🟢 v0.2.0

- ➕ Nineteen appendices, from the instruction set to the figure handbook.
  - 📚 The appendices carry the measurement definitions, the audit, the record, the evolution
    record, the instruction set, the arithmetic, the dataset, the figures, the toolchain, and the
    full reference list.
  - 🧮 The arithmetic appendix works the decomposition example term by term so that a reader can
    recompute every number in the main text.
- ➕ A documentation website under `docs/`: overview, report map, numbers, and changelogs.
  - 🌐 No build step; open `docs/index.html` in a browser.
- ✏️ Rewrote `README.md` as an emoji-term list with nested bullets.
- 🧹 Ignored `**/preview/` and `**/figure-data/`, so review renders stay out of the history.
- ✅ Build: 25 pages, 8 of main content and 17 of appendices; TeX Live 2026, pdfTeX 1.40.29,
  IEEEtran 1.8b.

## 🟡 v0.1.1

- ➕ Added the documentation site.
- ✏️ Rewrote the README with emoji terms.

## 🔵 v0.1.0

- 🎉 First release: the eight-page report source, the twelve figures, and the bibliography.
