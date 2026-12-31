"""Score anonymized model outputs against canonical reference modules."""
import argparse
import json
from pathlib import Path

from ailig_ai_sdk import Client


def score(client, rows):
    groups = {}
    identities = {}
    for row in rows:
        key = (row["blind_id"], row["mode"])
        cases = groups.setdefault(key, {})
        case = row["case"]
        if case in cases:
            raise ValueError("duplicate case")
        expected = client.check(row["reference"])
        if expected["status"] != "success":
            raise ValueError("invalid reference")
        identity = expected["canonical_sha256"]
        if identities.setdefault(case, identity) != identity:
            raise ValueError("inconsistent case reference")
        answer = client.check(row["source"])
        cases[case] = (answer["status"] == "success" and
                       answer["canonical_sha256"] == expected["canonical_sha256"])
    if not groups or len({frozenset(cases) for cases in groups.values()}) != 1:
        raise ValueError("paired cases required")
    return [{"blind_id": name, "mode": mode, "correct": sum(cases.values()),
             "total": len(cases), "cases": cases}
            for (name, mode), cases in sorted(groups.items())]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("binary")
    parser.add_argument("responses", type=Path)
    args = parser.parse_args()
    print(json.dumps(score(Client(args.binary), json.loads(args.responses.read_text(encoding="utf8"))),
                     indent=2))
