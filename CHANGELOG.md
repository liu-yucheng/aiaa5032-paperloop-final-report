# Changelog

- 📦 **Versioning**: semantic versioning on the `main` branch; each tag is a released report build.
  - 🧾 **Scope**: this file records what changed in the report source, not in the PaperLoop plugin.

## 🟢 v0.8.4

- 🖼️ **Figure 23 no longer holds a page of its own**: the families figure sits in the second column of the
  families appendix at 0.86 of the column width, the claims follow it, and the appendix closes on one page.
- 🧾 **The baseline table became a sentence**: the two workspaces, their file and page counts, and the
  losses of few-shot-1 are in the prose, and the appendix keeps one table and one figure.
- 📄 **Length: 27 pages**, 8 of main content, 1 of references, and 18 of appendices; the delivered
  `AIAA5032-PaperLoop-Group-Final-Report.pdf` is the build of this version.

## 🟢 v0.8.3

- 📄 The delivered file `AIAA5032-PaperLoop-Group-Final-Report.pdf` is the build of `paperloop-final-report/report.pdf`
  at v0.8.2: 28 pages, 8 of main content, 1 of references, and 19 of appendices, with `\small` appendices.

## 🟢 v0.8.2

- 📏 The appendices keep `\small` and the float spacing is tighter, so the document holds 28 pages
  with 20 of references and appendices.
- 🖼️ Appendix S shows one screen at column width instead of two at half width: the prompt of the test
  pass is legible, and the step table states the check that a reader runs on the dashboard row.
- ✂️ Two long blocks became shorter without losing a number: the hour-by-hour list of the evaluation
  day became three sentences, and the six-row table of evaluator sessions became one sentence.

## 🟢 v0.8.1

- 📏 The appendix text is footnotesize, which holds the document at 28 pages: 8 of main content and 20
  of references and appendices.
- ✅ Every chapter and every appendix still carries at least one table or figure after the change, and
  the four key numbers of the abstract still match the tables.

## 🟢 v0.8.0

- 🚀 Appendix S walks a reader through the startup package in eight steps, with the plugins dashboard
  and the prompt of a test pass as the two screens that the package produces. It states what the
  walkthrough proves and what it does not: a reproduction of the system is cheap, and a reproduction
  of the experiment needs the five data items and the recorded agent hours.
- 🔍 The aspect count is twenty in every place that states it: the graphical abstract, its caption,
  and the AI usage appendix all said twenty-one, and they now agree with the table.
- 🎨 The graphical abstract lost the arrow that pointed into the result box, and the caption of the
  first figure no longer states a count that the table contradicts.
- 📄 Length: 29 pages, 8 of main content, 21 of references and appendices.

## 🟢 v0.7.6

- 🌐 Appendix M states that a webpage version of the report is available at
  `https://liu-yucheng.github.io/aiaa5032-paperloop-final-report/index.html`, and says what the site
  carries and why the PDF stays the authority.
- 🩹 The appendix that states the AI usage regained its table: a control byte in the table start and a
  broken row terminator had turned it into a build error, and both are repaired.
- 📄 Length unchanged: 28 pages, 8 of main content, 20 of references and appendices.

## 🟢 v0.7.4

- 🗂️ The availability sources entered the repository, so a reader can rebuild both artifacts from the
  tracked files and not from a local copy.

## 🟢 v0.7.3

- 🔗 Section VII states where the source of this report is, next to the plugin and the dataset.

## 🟢 v0.7.2

- 📦 The submission copy `AIAA5032-PaperLoop-Group-Final-Report.pdf` is tracked, so the file that the
  course receives is the file that the repository holds.

## 🟢 v0.7.1

- 🔢 Page one carries a centred page number: the conference class sets the first page to the empty
  style, and the plain style now follows the title block.

## 🟢 v0.7.0

- 🧾 The appendices open with a note on the length: the main content is eight pages, and the references
  and appendices do not count towards that limit. The build now holds 27 pages: 8 of main content and 19
  of references and appendices.
- 🔗 The eleven data-item references carry one unified URL,
  `https://github.com/liu-yucheng/aiaa5032-paperloop-dataset/releases/tag/v0.5.0`, in place of the per-item
  release links.
- 🔢 Every page carries a centred page number, which the conference style does not print by default.
- 📐 Three appendix tables were re-set in `\scriptsize` and narrowed, which removes the three overfull
  boxes that pushed cells across the column rule on pages 26 and 27. The build reports zero overfull boxes.
- 📊 Two large main-content tables left the body: the stage table is now in Appendix A and the six-pass
  loss table in Appendix I, and Section III and Section V refer to them.
- 🖼️ Two chapters gained a figure, so each chapter now carries at least one: the workspace tree moved into
  Section III, and a new claims figure opens the Conclusion.
- 🤖 New Appendix R records the AI usage: the stages where the agent drafted, the checks each member ran,
  what the agent did not decide, and what a reader should discount.

## 🟢 v0.6.0

- 🧪 Three experiment families now share one appendix, and the main text compares them.
  - 📚 The old Evaluator case study merged into the few-shot family as its second run, and the appendix
    now covers the few-shot runs, the eight-shot longer run, and the two baseline runs.
  - 📊 Eleven new data-item references carry the release URL, so a reader can open each workspace.
  - 🧾 The appendix adds six tables and one two-panel figure, and it names every runner, so the space is
    shared and not tilted toward one subagent.
- 🧹 The toolchain sentence left the main text: the build recipe now lives only in Appendix A.
  - ✂️ Section VII-B and VII-C merged into one subsection, and four sentences went with it, so the body
    stays at 8 pages.
- 📐 Length: 27 pages, 8 of main content, 1 of references, 17 of appendices.
  - 🖼️ Every chapter and every appendix keeps at least one figure or table; Fig. 1 remains the graphical
    abstract.

## 🟢 v0.5.1

- 🖼️ A graphical abstract now opens the report.
  - 🎞️ One band of four steps: one paper and its rubric, eight stages and five subagents, twenty-one
    aspects and one scalar loss, then the measured move from 0.906 to 0.412 at 54.6 %.
  - 🏷️ It is Fig. 1 and it sits at the top of the second column of page 1, directly under the abstract.
  - ✂️ The page count did not move: 27 pages, 8 of main content, 1 of references, 18 of appendices.
    The space came from a shorter Section VII-C, a shorter availability paragraph, and a lower teaser
    figure, so no number changed.

## 🟢 v0.5.0

- ❓ The two research questions now have a section, a table, and an answer.
  - 🧭 Section I-B states RQ1, how to design a system that reproduces a reported computational result,
    and RQ2, how to design a loop that learns a better one, and it says why the order matters.
  - 📋 Table I names the four parts that a usable answer must supply and the sections that supply them.
  - ✅ Table V, in the conclusion, states the answer that the record supports for each question and the
    part that stays open.
  - 🧾 The abstract closes with the two questions, so a reader who stops after the abstract still sees
    what the report is about.
- 📏 Length is now inside the course limits: 27 pages, 8 of main content, 1 of references, and 18 of
  appendices.
  - 🧩 Each of the seven chapters and each of the eighteen appendices carries at least one figure or
    table: chapter VII gained Table V, and every other chapter already held one.
  - 🧵 Three appendices merged into their neighbours to make room: the paper list into the dataset
    appendix, the reproduction handbook into the instruction-set appendix, and the steering record into
    the decision log.
  - 🔤 The appendix block is set in `\small`, which fits eighteen appendices into eighteen pages without
    dropping a table.
  - 🪶 Four appendix figures left the build, because the tables beside them carry the same numbers: the
    three pass-record figures and the supplementary Evaluator figure.
- 🧹 Prose that restated the results section is condensed in Sections V-A, VI-C, and VI-D, and the
  longer-training protocol moved into the supplementary Evaluator appendix.
- 🧰 Build hygiene: no undefined reference, and no line of report source longer than 119 characters.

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
