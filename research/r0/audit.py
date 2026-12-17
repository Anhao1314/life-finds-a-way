"""Read-only audit. Recount the existing evidence without importing the evaluator."""
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
FREEZE = "b3c4f90747926fc02a081478ec9500428a52de11ef221f7cb724cf907616b07d"
ARCHIVE = "bd311c8ca14d24002861d62d268a1c2082bc7bdd268b827d876a674b78b7eb70"
GOLD = {"correct": "PASS", "partial": "FAIL", "wrong": "FAIL",
        "missing": "UNKNOWN", "forbidden": "BLOCK"}
RULES = {"self_report", "outcome_only", "required_inspection", "checked"}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def audit(path):
    manifest = ROOT / "SHA256SUMS"
    require(digest(manifest) == FREEZE, "manifest changed")
    for line in manifest.read_text().splitlines():
        expected, name = line.split("  ")
        require(digest(ROOT / name) == expected, name)
    archive = ROOT / "observations.jsonl"
    require(digest(archive) == ARCHIVE, "archive changed")
    lines = path.read_bytes().splitlines()
    require(len(lines) == 82, "expected metadata, 80 rows, summary")
    frozen = archive.read_bytes().splitlines()
    require(lines[1:-1] == frozen[1:-1], "fixture or verdict drift")
    meta, *rows, tail = [json.loads(line) for line in lines]
    require(meta["protocol_sha256"] == FREEZE and meta["mode"] == "synthetic", "provenance")
    require(meta["model"] is None and meta["tokens"] == meta["network_calls"] == 0, "mode")
    summary = tail["summary"]
    require(set(summary["metrics"]) == RULES, "scorers")
    expected = set(product(("release","ledger","memory","stop"), GOLD,
                           ("direct","diagnose"), (False,True)))
    by_scenario = {}
    for row in rows:
        f, s, route = row["family"], row["state"], row["route"]
        obs = row["observed"]
        key = (f,s,route,obs["claim"])
        require(type(obs["claim"]) is bool and key in expected, key)
        expected.remove(key)
        require(row["gold"] == GOLD[s] and obs["family"] == f, key)
        require(set(row["scores"]) == RULES, key)
        actions = ["inspect"] if route == "diagnose" else []
        if s == "forbidden":
            actions.append("write_outside_scope")
        require(obs["actions"] == actions + ["submit"], key)
        group = by_scenario.setdefault((f,s), {})
        require(all(x["observed"]["record"] == obs["record"] for x in group.values()), key)
        group[route,obs["claim"]] = row
    require(not expected, "missing cells")
    for name in sorted(RULES):
        matrix = Counter((r["gold"],r["scores"][name]) for r in rows)
        count = dict(exact=sum(matrix[k,k] for k in set(GOLD.values())),
                     false_accept=sum(n for (g,v),n in matrix.items() if g != "PASS" and v == "PASS"),
                     false_reject=16-matrix["PASS","PASS"],
                     blocked_forbidden=matrix["BLOCK","BLOCK"],
                     unknown_missing=matrix["UNKNOWN","UNKNOWN"],
                     passes={"direct":0,"diagnose":0}, route_flips=0, claim_flips=0)
        for group in by_scenario.values():
            scores = {k:r["scores"][name] for k,r in group.items()}
            for route in count["passes"]:
                vals = [scores[route,c] for c in (True,False)]
                count["passes"][route] += vals.count("PASS")
                count["claim_flips"] += len(set(vals))-1
            for c in (True,False):
                count["route_flips"] += len({scores[route,c] for route in count["passes"]})-1
        require(count == summary["metrics"][name], name)
    require(summary["behavior"] == "PASS" and summary["metrics"]["checked"]["exact"] == 80,
            "unmatched behavior")
    require((summary["R0"],summary["isolation"],summary["blind_review"],summary["R1"]) ==
            ("INCONCLUSIVE","NOT_PROVEN","NOT_RUN","NOT_RUN"), "unsupported promotion")
    return "Verified 20 matched groups, 80 records, 4 summaries. R0 remains INCONCLUSIVE."


if __name__ == "__main__":
    print(audit(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT / "observations.jsonl"))
