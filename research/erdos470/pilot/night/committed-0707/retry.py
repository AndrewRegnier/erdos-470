"""Continue only node-budget failures from the completed part of the variable screen."""
import argparse
from collections import Counter
from datetime import datetime
import fcntl
import hashlib
import json
import os
import sqlite3
import time
import variable as v

HERE = v.HERE


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--until', required=True)
    parser.add_argument('--budget', type=int, default=2500000)
    args = parser.parse_args()
    deadline = datetime.fromisoformat(args.until).timestamp()
    os.nice(12)
    with (HERE/'retry.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        data = list(v.rows())
        digest = hashlib.sha256((HERE/'variable.py').read_bytes()+(HERE.parent/'sweep.py').read_bytes()+repr(data).encode()).hexdigest()
        original = sqlite3.connect(f"file:{HERE}/variable.sqlite?mode=ro", uri=True)
        out = sqlite3.connect(HERE/'retry.sqlite')
        out.execute('CREATE TABLE IF NOT EXISTS attempts(id INTEGER,digest TEXT,budget INTEGER,result TEXT,nodes INTEGER,PRIMARY KEY(id,digest,budget))')
        counts = Counter()
        for i, signed in original.execute("SELECT id,digest FROM results WHERE result='budget' ORDER BY id").fetchall():
            if time.time() >= deadline:
                break
            if signed != digest:
                raise RuntimeError('Source mismatch')
            if out.execute("SELECT 1 FROM attempts WHERE id=? AND digest=? AND (budget>=? OR result='covered')",(i,digest,args.budget)).fetchone():
                continue
            factors, start = data[i]
            budget = [args.budget]
            try:
                v.visit(factors,len(factors),start,budget)
                result = 'covered'
            except v.Unresolved as exc:
                result = str(exc)
            cost = args.budget-budget[0]
            with out:
                out.execute('INSERT INTO attempts VALUES(?,?,?,?,?)',(i,digest,args.budget,result,cost))
            counts[result] += 1
            print(i, result, cost, flush=True)
        print('new results',dict(counts))
        out.close()
        original.close()


if __name__ == '__main__':
    main()
