"""Single-turn Codex CLI inference for the development and paired pilots."""
import argparse
import json
import subprocess
import tempfile
import time

import paired
import pilot

MODEL = "gpt-6.2-sol"


def infer(args, prompts):
    samples = []
    for case, prompt in prompts.items():
        with tempfile.TemporaryDirectory() as folder:
            command = ["codex", "exec", "--ephemeral", "--ignore-user-config",
                       "--no-read-memories", "--no-subagents", "--web-search", "disabled",
                       "--sandbox", "read-only", "--skip-git-repo-check", "-m", MODEL, "--json", "-"]
            start = time.perf_counter()
            result = subprocess.run(command, input=prompt, text=True, encoding="utf8",
                                    cwd=folder, stdout=subprocess.PIPE, check=True, timeout=180)
            elapsed = time.perf_counter() - start
        events = [json.loads(line) for line in result.stdout.splitlines() if line.startswith("{")]
        items = [event["item"] for event in events if event["type"] == "item.completed"]
        if len(items) != 1 or items[0]["type"] != "agent_message" or events[-1]["type"] != "turn.completed":
            raise ValueError("expected one direct model response")
        usage = events[-1]["usage"]
        usage["total_tokens"] = usage["input_tokens"] + usage["output_tokens"]
        samples.append(dict(blind_id=args.label, mode="prompt", case=case, source=items[0]["text"],
                            usage=usage, seconds=round(elapsed, 4)))
    return dict(adapter="codex exec", samples=samples)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("binary")
    parser.add_argument("label")
    parser.add_argument("suite", choices=["pilot", "paired"])
    args = parser.parse_args()
    if args.suite == "pilot":
        batch = infer(args, {key: pilot.PREFIX + task for key, task in pilot.TASKS.items()})
    else:
        batch = paired.collect(args, infer)
    print(json.dumps(batch, indent=2))
