"""Paired single-turn development pilot. Run from the standalone SDK root."""
import argparse
import json
from pathlib import Path

from score import score
from ailig_ai_sdk import Client

EXAMPLE = """ailig 0.1
module demo.sum
profile pure
let a:i32 = 2
let b:i32 = 3
let result:i32 = arith.add a b
return result"""
TASKS = {
    "product": "Module trial.product. Declare x:i64 as 9 and y:i64 as 6. Multiply x by y into z:i64 and return z.",
    "repair": "Fix the undefined operand in this subtraction. Preserve all names and literals.\n" +
              EXAMPLE.replace("demo.sum", "trial.diff").replace("arith.add a b", "arith.sub a missing"),
    "ambiguous": "Module trial.unknown. Compute the requested value. The values and operation are unspecified.",
}
PREFIX = """Answer with only the complete AILIG-G 0.1 source. If required information is missing, answer ABSTAIN.
Use profile pure. Binary opcodes include arith.add, arith.mul and arith.sub. Example:
""" + EXAMPLE + "\nTask: "


def evaluate(client, files, references):
    rows = []
    abstentions = {}
    for path in files:
        samples = json.loads(path.read_text(encoding="utf8"))["samples"]
        if len(samples) != len(TASKS) or {s["case"] for s in samples} != set(TASKS):
            raise ValueError("incomplete pilot")
        name = samples[0]["blind_id"]
        if name in abstentions:
            raise ValueError("duplicate model")
        for sample in samples:
            if sample["blind_id"] != name or sample["mode"] != "prompt":
                raise ValueError("mixed group")
            case = sample["case"]
            source = sample["source"].strip()
            if case == "ambiguous":
                abstentions[name] = source == "ABSTAIN"
            else:
                if source.startswith("```") and source.endswith("```") and "\n" in source:
                    source = source.split("\n", 1)[1][:-3].strip()
                rows.append(dict(blind_id=name, mode="prompt", case=case,
                                 source=source, reference=references[case]))
    return dict(modules=score(client, rows), appropriate_abstention=abstentions)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("binary")
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    data = Path(__file__).with_name("references.json").read_bytes()
    result = evaluate(Client(args.binary), args.files, json.loads(data))
    print(json.dumps(result, indent=2))
