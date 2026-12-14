"""Screen literal Box.ClosedBelow targets for a cutoff-independent index bound."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
import json
from math import isqrt
from pathlib import Path
import re
import sqlite3
import tempfile

HERE = Path(__file__).resolve().parent
SUB = Path.home() / ".cache/lefttosolve470/submission"
BOX = re.compile(r"⟨\[([⟨⟩0-9,truefals\s]*)\],(\d+),(\d+)⟩\s*:\s*Box\)\.ClosedBelow\s*\(10\s*\^\s*21\)")
SLOT = re.compile(r"⟨(\d+),(\d+),(true|false)⟩")


@lru_cache(None)
def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def screen(match):
    raw, start, count = match.groups()
    slots = SLOT.findall(raw)
    if ",".join("⟨" + ",".join(s) + "⟩" for s in slots) != raw:
        return None
    upper = Fraction(1)
    used = set()
    for p, e, fixed in slots:
        p, e = int(p), int(e)
        if p in used or not prime(p) or p == 2 or e < 1:
            return None
        used.add(p)
        if fixed == "true":
            upper *= Fraction(p**(e+1)-1, (p-1)*p**e)
        else:
            upper *= Fraction(p, p-1)
    q = max(3, int(start))
    for _ in range(int(count)):
        while q in used or not prime(q):
            q += 1
        upper *= Fraction(q, q-1)
        q += 1
    return upper


def main():
    files = {}
    for meta in sorted(SUB.glob("staged_*_meta.json")):
        folder = SUB / meta.name[:-10]
        for row in json.loads(meta.read_bytes()):
            files[row["rel"]] = (folder / row["rel"], row["branch"], row["kind"])
    counts = Counter()
    with tempfile.TemporaryDirectory(dir=HERE) as tmp:
        db = Path(tmp) / "coverage.sqlite"
        con = sqlite3.connect(db)
        con.executescript("""
            CREATE TABLE files(path TEXT PRIMARY KEY, branch TEXT, kind TEXT, bytes INTEGER, boxes INTEGER);
            CREATE TABLE boxes(path TEXT, line INTEGER, target TEXT, upper_ratio TEXT, excluded INTEGER);
            CREATE INDEX by_target ON boxes(target);
        """)
        for rel, (path, branch, kind) in files.items():
            data = path.read_bytes()
            total = 0
            if kind == "proofs":
                text = data.decode()
                line, offset = 1, 0
                for match in BOX.finditer(text):
                    upper = screen(match)
                    if upper is None:
                        continue
                    total += 1
                    line += text.count("\n", offset, match.start())
                    offset = match.start()
                    con.execute("INSERT INTO boxes VALUES(?,?,?,?,?)",
                                (rel, line, match[0], str(upper), upper <= 2))
            con.execute("INSERT INTO files VALUES(?,?,?,?,?)", (rel, branch, kind, len(data), total))
            counts[kind] += 1
            counts["files_with_boxes"] += bool(total)
        distinct, excluded = con.execute("""
            SELECT count(*), coalesce(sum(excluded),0) FROM
            (SELECT DISTINCT replace(target,' ','') AS k, excluded FROM boxes)
        """).fetchone()
        counts.update(distinct_boxes=distinct, excluded_by_index=excluded)
        con.commit()
        con.close()
        db.replace(HERE / db.name)
        report = dict(title="Cutoff-independent coverage", status="screened", counts=counts,
                      summary=f"Exact abundancy bounds exclude {excluded:,} of {distinct:,} distinct literal boxes at every size. Boxes can overlap within a proof.",
                      next="The closest case led to the two-prime test. Extend the parser to the other proof formats.")
        result = Path(tmp) / "coverage.json"
        result.write_text(json.dumps(report, indent=2))
        result.replace(HERE / result.name)
        print(counts)


if __name__ == "__main__":
    main()
