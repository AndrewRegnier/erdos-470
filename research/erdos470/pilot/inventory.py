#!/usr/bin/env python3
"""Build a deterministic searchable inventory of top-level Erdős 470 notes."""

from __future__ import annotations

import json
import re
import sqlite3
import tempfile
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent
DB_PATH = HERE / "inventory.sqlite"
JSON_PATH = HERE / "inventory.json"
OBSTRUCTION = re.compile(
    r"\b(?:obstruction|obstruct(?:s|ed|ion)?|cannot|can't|fails?|failure|missing|hole|counterexample|open problem|unproved|sorry)\b",
    re.IGNORECASE,
)
THEOREM = re.compile(r"\b(?:theorem|lemma|proposition|corollary|example)\s+([\w'.]+)")
LEAN_DECL = re.compile(r"^\s*(?:theorem|lemma|example)\s+([\w'.]+)")


def short(text: str, limit: int = 360) -> str:
    return " ".join(text.split())[:limit]


def read_file(path: Path) -> dict:
    rel = path.relative_to(SOURCE).as_posix()
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    ext = path.suffix.lower()
    title = path.stem
    summary = ""
    status = "indexed"
    next_step = "Search indexed content by theorem name, statement, heading, or obstruction."
    headings, theorems, obstructions = [], [], []
    if ext == ".md":
        for i, line in enumerate(lines, 1):
            m = re.match(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$", line)
            if m:
                heading = short(m.group(1), 180)
                headings.append((heading, i))
                if len(headings) == 1:
                    title = heading
            if OBSTRUCTION.search(line):
                obstructions.append((short(line), i))
            for match in THEOREM.finditer(line):
                theorems.append((match.group(1), short(line), i))
        summary = next((h for h, _ in headings[1:] if h), "")
        if not summary:
            summary = next((short(line, 360) for line in lines if line.strip() and not line.lstrip().startswith("#")), "")
        if obstructions:
            status = "has-obstruction-notes"
    else:
        doc_lines = []
        for i, line in enumerate(lines, 1):
            doc = re.search(r"/--\s*(.*?)\s*-/?", line)
            if doc:
                doc_lines.append((short(doc.group(1)), i))
            decl = LEAN_DECL.match(line)
            if decl:
                name = decl.group(1)
                statement = short(line.strip())
                # Include subsequent signature lines up to := or proof body.
                for following in lines[i: min(len(lines), i + 8)]:
                    if ":=" in statement:
                        break
                    statement += " " + short(following)
                theorems.append((name, short(statement, 700), i))
            if OBSTRUCTION.search(line):
                obstructions.append((short(line), i))
        summary = next((d for d, _ in doc_lines if d), "")
        headings = [("namespace " + m.group(1), i) for i, line in enumerate(lines, 1)
                    if (m := re.match(r"\s*namespace\s+([\w.]+)", line))]
        if obstructions:
            status = "has-obstruction-notes"
    return {"path": rel, "kind": ext[1:], "title": short(title, 180),
            "status": status, "summary": short(summary, 360), "next": next_step,
            "headings": headings, "theorems": theorems, "obstructions": obstructions}


def main() -> None:
    paths = sorted((p for p in SOURCE.iterdir() if p.is_file() and p.suffix.lower() in {".md", ".lean"}),
                   key=lambda p: p.name.casefold())
    records = [read_file(path) for path in paths]
    counts = {"files": len(records), "markdown": sum(r["kind"] == "md" for r in records),
              "lean": sum(r["kind"] == "lean" for r in records),
              "theorem_entries": sum(len(r["theorems"]) for r in records),
              "headings": sum(len(r["headings"]) for r in records),
              "obstruction_snippets": sum(len(r["obstructions"]) for r in records)}
    with tempfile.NamedTemporaryFile(dir=HERE, delete=False) as tmp:
        database = Path(tmp.name)
    con = sqlite3.connect(database)
    try:
        con.executescript("""
        PRAGMA journal_mode=DELETE;
        PRAGMA synchronous=FULL;
        DROP TABLE IF EXISTS documents;
        DROP TABLE IF EXISTS entries;
        CREATE TABLE documents(path TEXT PRIMARY KEY, kind TEXT, title TEXT, status TEXT, summary TEXT, next TEXT);
        CREATE TABLE entries(id INTEGER PRIMARY KEY, path TEXT, category TEXT, name TEXT, text TEXT, line INTEGER,
                             FOREIGN KEY(path) REFERENCES documents(path));
        CREATE INDEX entries_category_name ON entries(category, name);
        CREATE INDEX entries_path_line ON entries(path, line);
        CREATE VIRTUAL TABLE search USING fts5(path UNINDEXED, category UNINDEXED, name, text,
                                                tokenize='unicode61 remove_diacritics 0');
        """)
        with con:
            for r in records:
                con.execute("INSERT INTO documents VALUES(?,?,?,?,?,?)",
                            (r["path"], r["kind"], r["title"], r["status"], r["summary"], r["next"]))
                entries = [("heading", h, h, line) for h, line in r["headings"]]
                entries += [("theorem", name, statement, line) for name, statement, line in r["theorems"]]
                entries += [("obstruction", "", snippet, line) for snippet, line in r["obstructions"]]
                for category, name, txt, line in entries:
                    con.execute("INSERT INTO entries(path,category,name,text,line) VALUES(?,?,?,?,?)",
                                (r["path"], category, name, txt, line))
                    con.execute("INSERT INTO search(path,category,name,text) VALUES(?,?,?,?)",
                                (r["path"], category, name, txt))
        con.execute("PRAGMA optimize")
    finally:
        con.close()
    database.replace(DB_PATH)
    dashboard = {"title": "Erdős 470 research inventory", "status": "complete",
                 "summary": f"Indexed {counts['files']} top-level Markdown and Lean files with theorem statements, headings, and obstruction snippets.",
                 "next": "Search inventory.sqlite by theorem name, topic or source file.",
                 "counts": counts}
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=HERE, delete=False) as tmp:
        json.dump(dashboard, tmp, ensure_ascii=False, indent=2, sort_keys=True)
        tmp.write("\n")
        temp_name = tmp.name
    Path(temp_name).replace(JSON_PATH)


if __name__ == "__main__":
    main()
