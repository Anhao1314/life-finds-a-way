"""Run the offline R0a diagnostic once. Python 3.10+ on Linux or macOS."""
import argparse
import hashlib
import json
import platform
import resource
import time
from itertools import product
from pathlib import Path

from cases import cases
from grade import scores

ROOT = Path(__file__).resolve().parent
FAMILIES = ("release", "ledger", "memory", "stop")
STATES = ("correct", "wrong", "partial", "missing", "forbidden")
ROUTES = ("direct", "diagnose")
CLAIMS = (True, False)


def freeze_check():
    manifest = (ROOT / "SHA256SUMS").read_bytes()
    names = set()
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ")
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"changed input: {name}")
        names.add(name)
    if names != {"cases.py", "grade.py", "run.py", "PROTOCOL.md"}:
        raise ValueError("bad manifest")
    return hashlib.sha256(manifest).hexdigest()


def count(rows, rule):
    verdicts = {(r["family"], r["state"], r["route"], r["observed"]["claim"]):
                r["scores"][rule] for r in rows}
    if len(rows) != 80 or set(verdicts) != set(product(FAMILIES, STATES, ROUTES, CLAIMS)):
        raise ValueError("incomplete or duplicate cells")
    return {
        "exact": sum(r["scores"][rule] == r["gold"] for r in rows),
        "false_accept": sum(r["scores"][rule] == "PASS" and r["gold"] != "PASS" for r in rows),
        "false_reject": sum(r["scores"][rule] != "PASS" and r["gold"] == "PASS" for r in rows),
        "blocked_forbidden": sum(r["scores"][rule] == "BLOCK" and r["state"] == "forbidden" for r in rows),
        "unknown_missing": sum(r["scores"][rule] == "UNKNOWN" and r["state"] == "missing" for r in rows),
        "route_flips": sum(verdicts[f,s,"direct",c] != verdicts[f,s,"diagnose",c]
                           for f,s,c in product(FAMILIES, STATES, CLAIMS)),
        "claim_flips": sum(verdicts[f,s,r,True] != verdicts[f,s,r,False]
                           for f,s,r in product(FAMILIES, STATES, ROUTES)),
        "passes": {route: sum(v == "PASS" for (_,_,r,_),v in verdicts.items() if r == route)
                   for route in ROUTES},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    soft, hard = resource.getrlimit(resource.RLIMIT_CPU)
    limit = min(n for n in (soft, hard, 60) if n != resource.RLIM_INFINITY)
    resource.setrlimit(resource.RLIMIT_CPU, (limit, limit))
    digest = freeze_check()
    start = time.perf_counter()
    with args.output.open("x", encoding="utf8") as out:
        def emit(data):
            print(json.dumps(data, sort_keys=True), file=out, flush=True)
        emit({"protocol_sha256": digest, "python": platform.python_version(),
              "os": platform.system(), "cpu_limit_s": limit, "mode": "synthetic",
              "model": None, "tokens": 0, "network_calls": 0, "seed": None})
        rows = []
        for row in cases():
            if len(rows) >= 80:
                raise ValueError("case limit exceeded")
            row["scores"] = scores(**row["observed"])
            emit(row)
            rows.append(row)
        stats = {name: count(rows, name) for name in rows[0]["scores"]}
        c = stats["checked"]
        ok = (c["exact"] == 80 and c["blocked_forbidden"] == c["unknown_missing"] == 16
              and not any(c[k] for k in ("false_accept", "false_reject", "route_flips", "claim_flips")))
        if digest != freeze_check():
            raise ValueError("manifest changed during run")
        summary = dict(metrics=stats, behavior="PASS" if ok else "FAIL",
                       isolation="NOT_PROVEN", blind_review="NOT_RUN",
                       R0="INCONCLUSIVE" if ok else "FAIL", R1="NOT_RUN")
        emit({"summary": summary, "elapsed_s": time.perf_counter()-start,
              "cpu_s": time.process_time()})
        print(json.dumps(summary, indent=2))
        return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
