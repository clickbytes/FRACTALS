"""Structural check only; not a proof of physics."""
import json
from pathlib import Path
import sys

def validate(data):
    assert data["schema"] == "fractals.hypothesis.graph/1"
    assert data["max_depth"] == 6
    ns = data["nodes"]
    by_id = {n["id"]: n for n in ns}
    assert len(by_id) == len(ns), "duplicate ID"
    roots = [n for n in ns if not n["parents"]]
    assert len(roots) == 1 and roots[0]["id"] == "D0" and roots[0]["depth"] == 0
    for n in ns:
        d = n["depth"]
        assert type(d) is int and 0 <= d <= 6, n["id"]
        assert len(n["parents"]) == len(set(n["parents"])), n["id"]
        for p in n["parents"]:
            assert p in by_id and by_id[p]["depth"] < d, (n["id"], p)
        if n["parents"]:
            assert d == 1 + max(by_id[p]["depth"] for p in n["parents"]), n["id"]
        assert n["experiment"] and n["gate"] and n["owner"]
    return len(ns), sum(len(n["parents"]) for n in ns)

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"research/graph.json"
    n,e = validate(json.loads(path.read_text(encoding="utf-8")))
    print(f"PASS: {n} nodes, {e} parent edges, depth <= 6 (structure only)")
