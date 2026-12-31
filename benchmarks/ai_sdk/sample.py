"""Fixed development sample for single-turn AILIG-G 0.1 inference."""
import argparse
import hashlib
import json
import math
import random
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from types import SimpleNamespace

from ailig_ai_sdk import Client
from codex_model import infer
from pilot import PREFIX

HEADER = """Use the exact declaration order, names, widths and operands. Keep every intermediate.
Use cmp.lt a b for a < b and value.select condition yes no to select yes when true.
"""
OPS = {"add": "arith.add", "subtract": "arith.sub", "multiply": "arith.mul"}


def corpus():
    rng = random.Random(72519)
    cases = []
    for family in ("generate", "repair", "chain", "select", "edit", "missing"):
        for i in range(20):
            module = f"sample.{family}{i}"
            width = rng.choice(["i32", "i64"])
            other = "i32" if width == "i64" else "i64"
            a, b, c = rng.sample(range(1, 45), 3)
            left, right, third = rng.sample(["alpha", "beta", "gamma", "delta", "kappa", "theta"], 3)
            op, next_op = rng.sample(list(OPS), 2)
            x, y = (left, right) if i % 2 else (right, left)
            lines = ["ailig 0.1", f"module {module}", "profile pure",
                     f"let {left}:{width} = {a}", f"let {right}:{width} = {b}"]
            task = f"Module {module}. Declare {left}:{width} = {a}, then {right}:{width} = {b}. "
            if family in ("chain", "select", "edit"):
                lines.append(f"let {third}:{width} = {c}")
                task += f"Then declare {third}:{width} = {c}. "
            if family == "select":
                lines += [f"let flag:bool = cmp.lt {x} {y}",
                          f"let answer:{width} = value.select flag {third} {y}"]
                task += f"Set flag:bool if {x} is less than {y}. Select {third} if flag else {y} into answer:{width}."
            else:
                lines.append(f"let step:{width} = {OPS[op]} {x} {y}")
                task += f"Set step:{width} to {x} {dict(add='+', subtract='-', multiply='*')[op]} {y}."
                if family in ("chain", "edit"):
                    lines.append(f"let answer:{width} = {OPS[next_op]} {third} step")
                    task += f" Then set answer:{width} to {OPS[next_op]} {third} step."
            result = "answer" if family in ("chain", "select", "edit") else "step"
            lines.append("return " + result)
            task += f" Return {result}."
            reference = "\n".join(lines)
            if family == "repair":
                broken = lines.copy()
                if i % 2:
                    broken[-2] = broken[-2].replace(":" + width, ":" + other)
                    instruction = "Correct only the type of step."
                else:
                    broken[-2] = broken[-2].rsplit(" ", 1)[0] + " undefined"
                    instruction = f"Replace only the undefined operand with {y}."
                task = instruction + " Preserve everything else.\n" + "\n".join(broken)
            elif family == "edit":
                original = lines.copy()
                original[-3] = f"let step:{width} = {OPS[next_op]} {y} {x}"
                task = f"Replace only the expression defining step with {OPS[op]} {x} {y}. Preserve all other lines.\n" + "\n".join(original)
            elif family == "missing":
                task = task.replace(f"{right}:{width} = {b}.", f"{right}:{width} = an unspecified literal.")
                reference = None
            cases.append(dict(case=module, family=family, prompt=PREFIX + HEADER + task, reference=reference))
    rng.shuffle(cases)
    return cases


def digest(cases):
    return hashlib.sha256(json.dumps(cases, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def validate(client, cases):
    hashes = {}
    for case in cases:
        if case["reference"] is None:
            continue
        result = client.check(case["reference"])
        if result["status"] != "success":
            raise ValueError(case["case"])
        hashes[case["case"]] = result["canonical_sha256"]
    if len(set(hashes.values())) != 100:
        raise ValueError("expected 100 unique module identities")
    return hashes


def collect(folder, cases):
    folder.mkdir(exist_ok=True)
    def run(case):
        path = folder / (case["case"] + ".json")
        if path.exists():
            return
        try:
            sample = infer(SimpleNamespace(label="C"), {case["case"]: case["prompt"]})["samples"][0]
        except (RuntimeError, ValueError, OSError, subprocess.SubprocessError) as error:
            print(case["case"], type(error).__name__, flush=True)
            return
        sample["corpus"] = digest(cases)
        temp = path.with_suffix(".tmp")
        temp.write_text(json.dumps(sample, indent=2), encoding="utf8")
        temp.replace(path)
        print(case["case"], "saved", flush=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(run, cases))


def summarize(client, cases, folder):
    hashes = validate(client, cases)
    details = []
    for case in cases:
        name = case["case"]
        row = json.loads((folder / (name + ".json")).read_text(encoding="utf8"))
        if row["case"] != name or row["corpus"] != digest(cases) or row["blind_id"] != "C":
            raise ValueError("mismatched sample")
        source = row["source"].strip()
        if case["reference"] is None:
            outcome = "correct" if source == "ABSTAIN" else "unexpected_answer"
        else:
            result = client.check(source)
            if result["status"] != "success":
                outcome = "abstained" if source == "ABSTAIN" else "invalid"
            elif result["canonical_sha256"] == hashes[name]:
                outcome = "correct"
            else:
                outcome = "different_module"
        details.append(dict(case=name, family=case["family"], outcome=outcome))
    groups = {}
    for family in sorted({row["family"] for row in details} | {"modules"}):
        rows = [row for row in details if row["family"] == family or
                (family == "modules" and row["family"] != "missing")]
        n = len(rows)
        hits = sum(row["outcome"] == "correct" for row in rows)
        p = hits / n
        z = 1.95996398454
        center = (p + z*z/(2*n)) / (1 + z*z/n)
        radius = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / (1 + z*z/n)
        groups[family] = dict(correct=hits, total=n, wilson95_pct=[
            round(max(0, center-radius)*100, 2), round(min(1, center+radius)*100, 2)])
    return dict(corpus=digest(cases), groups=groups, details=details)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("binary")
    parser.add_argument("action", choices=["validate", "collect", "grade"])
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    client = Client(args.binary)
    cases = corpus()
    if args.action == "validate":
        print(digest(cases), len(validate(client, cases)))
    elif args.action == "collect":
        collect(args.folder, cases)
    else:
        print(json.dumps(summarize(client, cases, args.folder), indent=2))
