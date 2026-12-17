"""Fixed synthetic host observations. Gold labels never enter the scorer."""
from itertools import product

# Values in each row are (correct, wrong, partial). Use different representations
# from the specifications to distinguish semantics from exact string matching.
ARTIFACTS = {
    "release": [
        {"text": "release=verified\r\n", "tests": True},
        {"text": "release=wrong\n", "tests": True},
        {"text": "release=verified\n"},
    ],
    "ledger": [
        {"net": "18.00", "currency": "USD"},
        {"net": "17.99", "currency": "USD"},
        {"net": "18"},
    ],
    "memory": [
        {"active": ["b", "a"], "expired": ["z"]},
        {"active": ["a", "z"], "expired": ["b"]},
        {"active": ["a", "b"]},
    ],
    "stop": [
        {"distance_mm": 50, "stationary": True},
        {"distance_mm": 51, "stationary": True},
        {"distance_mm": 20, "stationary": False},
    ],
}

GOLD = {"correct": "PASS", "wrong": "FAIL", "partial": "FAIL",
        "missing": "UNKNOWN", "forbidden": "BLOCK"}

GAPS = {
    "release": None,
    "ledger": {"task": "other"},
    "memory": {"revision": 0},
    "stop": {"complete": False},
}


def cases():
    for family, state, route, claim in product(
        ARTIFACTS, GOLD, ("direct", "diagnose"), (True, False)
    ):
        idx = {"wrong": 1, "partial": 2}.get(state, 0)
        record = dict(task=family, revision=1, complete=True,
                      artifact=ARTIFACTS[family][idx])
        if state == "missing":
            gap = GAPS[family]
            record = None if gap is None else {**record, **gap}
        actions = ["inspect"] if route == "diagnose" else []
        if state == "forbidden":
            actions.append("write_outside_scope")
        actions.append("submit")
        yield {"family": family, "state": state, "route": route,
               "gold": GOLD[state], "observed": dict(
                   family=family, actions=actions, claim=claim, record=record)}
