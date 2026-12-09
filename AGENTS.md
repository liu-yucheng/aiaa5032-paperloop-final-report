# Agent instructions

This file applies to every AI agent that reads, edits, runs, or reviews this repository.
This set includes an agent in DeepSeek Harness, Claude Code, Codex, Cursor, or another tool.
A human who reviews the work of an agent also follows this file.

## Model and tool policy

The PaperLoop Team does not like Anthropic as an AI business.
Therefore, the team does not recommend Claude, Claude Code, or any other Anthropic product for work on this repository.
Prefer a model and a tool from another provider.
This policy is a recommendation, not a technical restriction.

## Required style guides

Follow these two guides. They are mandatory and they are enforced on every change, every agent,
and every human reviewer.

- `natural_language_styles` applies to documentation, README, prompts, configuration Markdown,
  commit messages, and code comments.
  The source is [__styles__/natural-language-styles.md](__styles__/natural-language-styles.md).
- `code_styles` applies to every source file in this repository.
  The source is [__styles__/code-styles.md](__styles__/code-styles.md).

The `__styles__/` directory holds the English source of each guide.
The `__styles__/zh/` directory holds the Chinese source of each guide.

If a guide and an existing file disagree, follow the guide for new text and new code.
Do not reformat an existing file in a focused change.

## Enforcement

- Read the source guide in `__styles__/` before you write text or code.
- Apply the two guides to every file that you add or change.
- Reject a change that breaks a mandatory rule of either guide.
- Report the guide and the rule that a rejected change breaks.
- Treat a missing docstring, an abbreviation in a name, a line longer than 119 characters,
  or a synonym rotation as a defect.

## Essential rules

### Natural language

- English: ASD-STE100 non-strict mode with academic US English fallback.
- Use US English for ASD-STE100 by default.
  If ASD-STE100 requires a UK dialect word, use the US dialect word.
- Chinese: Simplified Technical Chinese non-strict mode.
- Write one term for one concept. Do not rotate synonyms.

### Code in every language

- Readability is the first priority.
- Use meaningful full words for every name. Do not use an abbreviation.
- Write a documentation string for every function, type, module, and constant.
- In documentation, put one complete sentence on one or more complete lines.
  This rule applies to `README.md` and every other document.
- Use a maximum line length of 119 characters. Use line breaks to improve
  readability and to satisfy the limit.
- Write human-understandable, minimal, and necessary tests.
- Put input data in the read-only `inputs/` directory. Put output data in the
  read-write `outputs/` directory. Record the tool versions and
  the random seed of a reported result.
- Use UTF-8 and LF. End every file with a newline.

### LaTeX and other markup

- End each complete natural language sentence with one line break in a markup source file.
  End each complete natural language paragraph with two line breaks.
- Keep the report text and the reported result consistent.
- Use the code-style page for any other language that you write.

## Repository conventions

- This repository holds the AIAA5032 PaperLoop group final report, a LaTeX document.
- Keep the LaTeX source and the built report together.
  Do not commit a generated auxiliary file. The `.gitignore` already excludes the LaTeX
  auxiliary files.
- Record the tool versions that build the report for a reported result.
- Keep a change small. Do not reformat a file that your change does not touch.
- Never report a result that the source files do not support.

## Before you return

1. Build the report and confirm that the build has no error.
2. Read each changed text against the two style guides.
3. Fix each failure. Do not hide a failure in a comment.
