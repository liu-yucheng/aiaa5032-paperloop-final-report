# aiaa5032-paperloop-final-report

- 📄 **What**: the AIAA5032 PaperLoop group final report, written in LaTeX.
  - 🎯 **Scope**: a training loop for an agentic paper-reproduction system, measured over four papers and
    six recorded passes, plus a supplementary six-session cohort that measures the Evaluator alone.
  - 📏 **Length**: 8 pages of main content, which is the course limit, one page of references, and 21 pages
    of appendices. References and appendices do not count toward the limit.
- 🧩 **Contents**:
  - 📂 [`paperloop-final-report/`](./paperloop-final-report): the report.
    - 📜 `report.tex`: the entry source, plus the section and appendix includes.
    - 🧱 `report-/`: one directory per section and per appendix, and one figure per chapter.
    - 🔢 `figure-data/figure-data.json`: every plotted number, written by the figure script.
    - 🛠️ `make-figures.py`: the single script that draws all thirteen figures.
  - 📚 **Evidence**: eleven archived data items, which are the only experiment data the main content
    draws on. Appendix U introduces each item, one subsection and one citation per item, and the table
    there marks the items that support no claim in the report.
  - 🗂️ [`docs/`](./docs): the documentation website of this repository.
  - 📚 [`paperloop-final-report/related-works/`](./paperloop-final-report/related-works): the cited papers.
- 🔁 **Rebuild**:
  - 🐍 `python make-figures.py`: redraw every figure as vector PDF and review PNG.
  - 🧾 `pdflatex report.tex` twice: build the PDF. The reference list is inline, so no BibTeX pass runs, and a
    third pass changes nothing.
  - ✅ Check `figure-data.json` against the record when a number changes.
- 🧭 **Sources**:
  - 🔌 Plugin: [aiaa5032-paperloop](https://github.com/liu-yucheng/aiaa5032-paperloop).
  - 🗃️ Dataset and passes: [aiaa5032-paperloop-dataset](https://github.com/liu-yucheng/aiaa5032-paperloop-dataset).
- 🧑‍🤝‍🧑 **Team**: LIU Yucheng, HUANG Junkai, RONG Yan, CHEN Fangda, LIU Chang.

## The PaperLoop Team

The PaperLoop Team develops and maintains this plugin:

- LIU Yucheng
- HUANG Junkai
- RONG Yan
- CHEN Fangda
- LIU Chang

All members are supposed to contribute equally.
Audit your contribution and treat your teammates equally.

## Copyright

```text
Copyright (C) 2026 The PaperLoop Team. Released under the GNU AGPL 3.0 and CC BY-NC-SA 4.0 Licenses.

Textual contents are released under the GNU AGPL 3.0 License.
See [LICENSE](./LICENSE) and https://www.gnu.org/licenses/agpl-3.0.txt.

Non-textual contents are released under the CC BY-NC-SA 4.0 License.
See [license-2](./license-2) and https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.txt.
```
