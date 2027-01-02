#!/usr/bin/env python3
"""Minimal example: capabilities + check using the AILIG AI SDK client.

Requires:
  - Built binary: cargo build --locked --bin ailig-ai-sdk
  - Environment: AILIG_SDK_BIN pointing to the binary
  - pip install -e ./sdk/python
"""
import os
import sys
from ailig_ai_sdk import Client

def main() -> None:
    binary = os.environ.get("AILIG_SDK_BIN")
    if not binary:
        print("Set AILIG_SDK_BIN to the path of the ailig-ai-sdk binary", file=sys.stderr)
        sys.exit(1)

    client = Client(binary)
    print("=== capabilities ===")
    print(client.capabilities())

    source = """ailig 0.1
module example
profile pure
let left:i32 = 20
let right:i32 = 22
let answer:i32 = arith.add left right
return answer
"""
    print("\n=== check ===")
    print(client.check(source))

if __name__ == "__main__":
    main()
