"""Unify the PaperLoop plugin and dataset bibliography entries in both reports."""

import pathlib

PLUGIN_KEY = "paperloop2026dshplugin"
DATASET_KEY = "paperloop2026dataset"
AUTHORS = "Y.~Liu, J.~Huang, Y.~Rong, F.~Chen, and C.~Liu"
PLUGIN_TITLE = "{PaperLoop}: A {DeepSeek} {Harness} plugin for autonomous paper reproduction and self-evolution"
DATASET_TITLE = "{PaperLoop} dataset: papers, baseline workspaces, and recorded passes"
PLUGIN_URL = "https://github.com/liu-yucheng/aiaa5032-paperloop"
DATASET_URL = "https://github.com/liu-yucheng/aiaa5032-paperloop-dataset"

PLUGIN_MISC = (
    "@misc{" + PLUGIN_KEY + ",\n"
    "  author       = {Liu, Yucheng and Huang, Junkai and Rong, Yan and Chen, Fangda and Liu, Chang},\n"
    "  title        = {{PaperLoop}: A DeepSeek Harness Plugin for Autonomous Paper Reproduction and "
    "Self-Evolution},\n"
    "  year         = {2026},\n"
    "  howpublished = {\\url{" + PLUGIN_URL + "}}\n"
    "}\n"
)
DATASET_MISC = (
    "@misc{" + DATASET_KEY + ",\n"
    "  title        = {{PaperLoop} Dataset: Papers, Baseline Workspaces, and Recorded Passes},\n"
    "  author       = {Liu, Yucheng and Huang, Junkai and Rong, Yan and Chen, Fangda and Liu, Chang},\n"
    "  year         = {2026},\n"
    "  howpublished = {\\url{" + DATASET_URL + "}}\n"
    "}\n"
)
PLUGIN_BIBITEM = (
    "\\bibitem{" + PLUGIN_KEY + "}\n"
    + AUTHORS + ", ``" + PLUGIN_TITLE + ",'' 2026. [Online]. Available:\n"
    "\\url{" + PLUGIN_URL + "}\n"
)
DATASET_BIBITEM = (
    "\\bibitem{" + DATASET_KEY + "}\n"
    + AUTHORS + ", ``" + DATASET_TITLE + ",'' 2026. [Online]. Available:\n"
    "\\url{" + DATASET_URL + "}\n"
)


def read(path):
    """Read a file with LF line endings."""
    return pathlib.Path(path).read_text(encoding="utf-8").replace("\r\n", "\n")


def write(path, text):
    """Write a file with LF line endings."""
    pathlib.Path(path).write_text(text, encoding="utf-8", newline="\n")


def replace_bib_entries(text):
    """Replace the two @misc entries with the unified ones."""
    start_plugin = text.index("@misc{paperloop2026repository")
    start_dataset = text.index("@misc{paperloop2026dataset")
    end_dataset = text.index("}", text.index("howpublished", start_dataset)) + 1
    end_dataset = text.index("\n", end_dataset) + 1
    head = text[:start_plugin]
    tail = text[end_dataset:]
    return head + PLUGIN_MISC + "\n" + DATASET_MISC + tail


def replace_bibitems(text):
    """Replace the two bibitem blocks with the unified ones."""
    start_plugin = text.index("\\bibitem{paperloop2026repository")
    start_dataset = text.index("\\bibitem{paperloop2026dataset}")
    tail = text[start_dataset:]
    tail = tail[tail.index("\n") + 1:]
    return text[:start_plugin] + PLUGIN_BIBITEM + "\n" + DATASET_BIBITEM + tail


GROUP = pathlib.Path("D:/Program-Files/aiaa5032/aiaa5032-paperloop-final-report/paperloop-final-report")
INDIVIDUAL = pathlib.Path("D:/Program-Files/aiaa5032/aiaa5032-liu-yucheng-final-report/liu-yucheng-20833477-final-report")

problems = []
for root in (GROUP, INDIVIDUAL):
    bib = root / "report-/refs.bib"
    text = read(bib)
    if "@misc{paperloop2026dataset" in text:
        write(bib, replace_bib_entries(text))
    refs = root / "report-/refs.tex"
    text = read(refs)
    if "\\bibitem{paperloop2026repository" in text:
        write(refs, replace_bibitems(text))
    for path in list(root.glob("report-/*/*.tex")):
        body = read(path)
        if "paperloop2026repository" in body:
            write(path, body.replace("paperloop2026repository", PLUGIN_KEY))
        if "paperloop2026dataset" not in body and "paperloop2026dataset" in body:
            problems.append(str(path))

print("unified entries; problems:", problems)
