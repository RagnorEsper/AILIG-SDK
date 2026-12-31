"""Collect paired revisions using the same initial answer in both conditions."""
import argparse
import json
import subprocess
import time
from pathlib import Path

from ailig_ai_sdk import Client
from pilot import PREFIX
from score import score

HERE = Path(__file__).resolve().parent
TASKS = {
    "offset": "Module held.offset. Declare p:i32 = 17 and q:i32 = 8. Subtract q from p into out:i32. Return out.",
    "chain": "Module held.chain. Declare a:i64 = 4 and b:i64 = 7. Add a and b into c:i64. Multiply c by b into d:i64. Return d.",
    "fix": """Repair the wrong type of total. Preserve names, operation and values.
ailig 0.1
module held.fix
profile pure
let m:i32 = 5
let n:i32 = 11
let total:i64 = arith.add m n
return total""",
    "missing": "Module held.missing. Declare a:i32 = 3. Multiply a by the unknown input literal and return the product.",
}
MODES = ("initial", "review", "sdk")


def normalize(source):
    source = source.strip()
    if source.startswith("```") and source.endswith("```") and "\n" in source:
        return source.split("\n", 1)[1][:-3].strip()
    return source


def infer(args, prompts):
    command = ["node", str(args.collector.resolve()), args.edge, str(args.model.resolve()), args.label]
    result = subprocess.run(command, input=json.dumps(prompts), text=True, encoding="utf8",
                            cwd=args.collector.resolve().parent, stdout=subprocess.PIPE, check=True, timeout=300)
    batch = json.loads(result.stdout)
    if [s["case"] for s in batch["samples"]] != list(prompts):
        raise ValueError("unexpected response order")
    return batch


def collect(args, generate=infer):
    client = Client(args.binary)
    prompts = {case: PREFIX + task for case, task in TASKS.items()}
    batch = generate(args, prompts)
    revisions = {}
    for sample in batch["samples"]:
        case = sample["case"]
        start = time.perf_counter()
        check = client.check(normalize(sample["source"]))
        sample["check_seconds"] = time.perf_counter() - start
        sample["check"] = check
        sample["mode"] = "initial"
        for mode in ("review", "sdk"):
            feedback = ""
            if mode == "sdk":
                feedback = "\nValidator output: " + json.dumps(check, separators=(",", ":"))
            revisions[case + "/" + mode] = (prompts[case] + "\nPrevious response:\n" +
                sample["source"] + feedback + "\nReview the previous response. Give only the final source or ABSTAIN.")
    second = generate(args, revisions)
    for sample in second["samples"]:
        sample["case"], sample["mode"] = sample["case"].split("/")
        batch["samples"].append(sample)
    return batch


def grade(client, paths):
    refs = json.loads((HERE / "held.json").read_text(encoding="utf8"))
    rows = []
    summary = []
    seen = set()
    replay = []
    for path in paths:
        samples = json.loads(path.read_text(encoding="utf8"))["samples"]
        name = samples[0]["blind_id"]
        if name in seen:
            raise ValueError("duplicate model")
        seen.add(name)
        indexed = {(s["case"], s["mode"]): s for s in samples}
        required = {(case, mode) for case in TASKS for mode in MODES}
        if len(samples) != len(required) or set(indexed) != required or any(
                s["blind_id"] != name for s in samples):
            raise ValueError("incomplete or mixed group")
        for case in TASKS:
            first = indexed[case, "initial"]
            if first["check"] != client.check(normalize(first["source"])):
                raise ValueError("validator feedback differs")
        for mode in MODES:
            attempts = [indexed[case, step] for case in TASKS
                        for step in (("initial",) if mode == "initial" else ("initial", mode))]
            summary.append(dict(blind_id=name, mode=mode,
                abstained=normalize(indexed["missing", mode]["source"]) == "ABSTAIN",
                tokens=sum(s["usage"]["total_tokens"] for s in attempts),
                seconds=round(sum(s["seconds"] for s in attempts) +
                              sum(s["check_seconds"] for s in attempts if mode == "sdk" and s["mode"] == "initial"), 4)))
            for case, reference in refs.items():
                rows.append(dict(blind_id=name, mode=mode, case=case,
                                 source=normalize(indexed[case, mode]["source"]), reference=reference))
        for case in refs:
            selected = "initial" if indexed[case, "initial"]["check"]["status"] == "success" else "sdk"
            replay.append(dict(blind_id=name, case=case, selected=selected))
    modules = score(client, rows)
    outcomes = {(row["blind_id"], row["mode"]): row["cases"] for row in modules}
    for item in replay:
        item["correct"] = outcomes[item["blind_id"], item["selected"]][item["case"]]
    return dict(modules=modules, metrics=summary, offline_replay=replay)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("binary")
    commands = parser.add_subparsers(required=True)
    run = commands.add_parser("collect")
    run.add_argument("collector", type=Path)
    run.add_argument("edge")
    run.add_argument("model", type=Path)
    run.add_argument("label")
    evaluate = commands.add_parser("grade")
    evaluate.add_argument("files", type=Path, nargs="+")
    args = parser.parse_args()
    result = collect(args) if hasattr(args, "model") else grade(Client(args.binary), args.files)
    print(json.dumps(result, indent=2))
