"""Long-sentence and translationese lint for chapter bodies (quotations excluded).

Usage (repo root):
  python -I tools/style_lint.py [--rev REV] [--chapter PREFIX] [--list] [--limit 45]

Counts, per chapter: sentences (split at 。！？；) whose Chinese characters outside quotation
marks exceed --limit; clauses (split at ，、：) over 25 characters; runs of three or more 的 in one
clause; bracketed asides （…） in body text; English-shaped patterns (正是…的, 之所以…是因为,
作为…, 对于…, 一种, 这一, 进行, 被). --list prints every long sentence for rewriting.
--rev compares a git revision instead of the working tree (e.g. --rev 0462e05).
"""
import argparse
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HAN = re.compile(r"[一-鿿]")


def text_of(name, rev):
    if rev:
        r = subprocess.run(["git", "show", f"{rev}:each_chapter/{name}"], cwd=ROOT, capture_output=True)
        return r.stdout.decode("utf-8") if r.returncode == 0 else ""
    return (ROOT / "each_chapter" / name).read_text(encoding="utf-8")


def body_paragraphs(t):
    t = re.split(r"^## 注释与引用\s*$", t.replace("\r\n", "\n"), flags=re.M)[0]
    return [p.strip() for p in re.split(r"\n\s*\n", t) if p.strip() and not p.lstrip().startswith("#")]


def strip_quotes(s):
    s = re.sub(r"“[^”]*”", "“”", s)
    s = re.sub(r"\[\d+\]|〔\d+〕|【原文待核】|\*\*", "", s)
    return s


def han(s):
    return len(HAN.findall(s))


PATTERNS = {
    "正是…": r"正是", "之所以": r"之所以", "作为": r"作为", "对于": r"对于",
    "一种": r"一种", "这一": r"这一", "进行": r"进行", "被": r"被", "（括注）": r"（[^）]{4,}）",
}


def lint(paras, limit):
    longs, long_clauses, de3 = [], 0, 0
    pat = dict.fromkeys(PATTERNS, 0)
    total = 0
    for i, p in enumerate(paras, 1):
        q = strip_quotes(p)
        total += han(q)
        for k, rx in PATTERNS.items():
            pat[k] += len(re.findall(rx, q))
        for s in re.split(r"[。！？；]", q):
            if han(s) > limit:
                longs.append((i, han(s), s.strip()))
            for c in re.split(r"[，、：——]", s):
                if han(c) > 25:
                    long_clauses += 1
                if c.count("的") >= 3:
                    de3 += 1
    return {"chars": total, "long": longs, "long_clauses": long_clauses, "de3": de3, "pat": pat}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rev")
    ap.add_argument("--chapter")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--limit", type=int, default=45)
    a = ap.parse_args()
    names = sorted(p.name for p in (ROOT / "each_chapter").glob("*.md"))
    if a.chapter:
        names = [n for n in names if n.split(".")[0] == a.chapter or n.startswith(a.chapter + "_")]
    for n in names:
        r = lint(body_paragraphs(text_of(n, a.rev)), a.limit)
        k = max(r["chars"], 1) / 1000
        pats = " ".join(f"{key}{v}" for key, v in r["pat"].items() if v)
        print(f"{n[:14]:14} 字{r['chars']:6} 长句>{a.limit}:{len(r['long']):3} 长分句>25:{r['long_clauses']:3} "
              f"三的:{r['de3']:3} | {pats}")
        if a.list:
            for i, length, s in r["long"]:
                print(f"   段{i} [{length}] {s}")


if __name__ == "__main__":
    main()
