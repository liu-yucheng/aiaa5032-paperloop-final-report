# Changelog

- 📦 **Versioning**: semantic versioning on the `main` branch; each tag is a released report build.
  - 🧾 **Scope**: this file records what changed in the report source, not in the PaperLoop plugin.

## 🟢 v0.3.0

- 🧪 The supplementary Evaluator cohort enters the report.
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
