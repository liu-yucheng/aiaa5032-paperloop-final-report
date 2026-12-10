"""Apply the requested front-matter and availability edits to the group report."""

import pathlib


def read_crlf(path):
    """Read a text file and return its text with LF line endings."""
    return pathlib.Path(path).read_text(encoding="utf-8").replace("\r\n", "\n")


def write_crlf(path, text):
    """Write a text file back with CRLF line endings."""
    pathlib.Path(path).write_text(text.replace("\n", "\r\n"), encoding="utf-8")


MAIN = "report.tex"
PAIRS_MAIN = [
    (
        r"\IEEEauthorblockA{\textit{Thrust of Artificial Intelligence} \\",
        r"\IEEEauthorblockA{\textit{Course AIAA5032, Artificial Intelligence Thrust} \\",
    ),
    (
        r"\thanks{All five authors contributed equally to the course project. The PaperLoop plugin is",
        r"\thanks{All five authors are supposed to contribute equally. The PaperLoop plugin is",
    ),
]

text = read_crlf(MAIN)
for old, new in PAIRS_MAIN:
    assert old in text, old
    text = text.replace(old, new)
write_crlf(MAIN, text)

AVAILABILITY = "report-/chapter-conclusion-/section-availability.tex"
OLD_AVAILABILITY = (
    "agent.\n"
    "The toolchain of the report is TeX Live 2026 with pdfTeX 1.40.29 and IEEEtran 1.8b, and the "
    "figures\nare built by \\texttt{make-figures.py} from the same records.\n"
)
NEW_AVAILABILITY = "agent.\n"

body = read_crlf(AVAILABILITY)
assert OLD_AVAILABILITY in body, body[-260:]
write_crlf(AVAILABILITY, body.replace(OLD_AVAILABILITY, NEW_AVAILABILITY))
print("front matter, thanks note, and availability edited")
