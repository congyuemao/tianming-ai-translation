"""Replace whole body paragraphs of a chapter by number (numbering as polish_guard: blank-line
blocks before ## 注释与引用, heading lines included, starting at 1).

Usage (repo root): python -I tools/replace_paras.py <chapter-prefix> <edits-file>
The edits file holds blocks that start with a line "[N]" followed by the new paragraph text
(one or more lines up to the next "[N]" line or end of file). The notes section is untouched.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from add_note import chapter_path  # noqa: E402


def main():
    path = chapter_path(sys.argv[1])
    edits = {}
    cur = None
    for line in Path(sys.argv[2]).read_text(encoding="utf-8").replace("\r\n", "\n").split("\n"):
        m = re.fullmatch(r"\[(\d+)\]\s*", line)
        if m:
            cur = int(m.group(1))
            edits[cur] = []
        elif cur is not None:
            edits[cur].append(line)
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    head = re.search(r"^## 注释与引用\s*$", text, re.M)
    body, notes = (text[: head.start()], text[head.start():]) if head else (text, "")
    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    for n, lines in edits.items():
        new = "\n".join(lines).strip()
        if not 1 <= n <= len(paras):
            raise SystemExit(f"paragraph {n} out of range 1..{len(paras)}")
        if paras[n - 1].startswith("#") != new.startswith("#"):
            raise SystemExit(f"paragraph {n}: heading/body mismatch")
        paras[n - 1] = new
    out = "\n\n".join(paras) + "\n\n" + notes if notes else "\n\n".join(paras) + "\n"
    path.write_text(out, encoding="utf-8", newline="\n")
    print(f"{path.name}: replaced {sorted(edits)}")


if __name__ == "__main__":
    main()
