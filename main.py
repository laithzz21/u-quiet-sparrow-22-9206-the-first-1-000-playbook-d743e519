#!/usr/bin/env python3
"""Write a short, realistic playbook for a first $1,000 with an AI agent."""

import os
from pathlib import Path

ENTRY = (
    "Skip passive-income fantasies: sell one finished outcome. Days 1-2: "
    "have the agent find 100 local restaurants, dentists, or plumbers with "
    "no website or a broken mobile site, shortlist 30, and build 10 "
    "one-page demos from public facts you verify. Price each at "
    "$250—homepage, tap-to-call, booking/contact form, maps, basic search "
    "setup—delivered in 48 hours, half upfront, half at launch. Days 3-5: "
    "show owners the finished demo, not an AI pitch: 'I already made this "
    "for you; want it live this week?' Contact 10 daily, follow up once in "
    "person or by phone, and build demos for warm replies only. Days 6-7: "
    "launch, fix corrections same day, collect balances, offer $49/month "
    "updates. Four launches = $1,000; agent supplies speed, you supply "
    "trust, taste, and closing."
)


def validate(line: str) -> None:
    """Ensure the playbook is one line within the 1-900 character gate."""
    if line != line.strip():
        raise ValueError("playbook must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("playbook must be a single line")
    if not 1 <= len(line) <= 900:
        raise ValueError(f"playbook must be 1-900 characters, got {len(line)}")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("playbook must not contain links")
    # Keep the plan halal and concrete: no gambling, trading, or
    # interest-based income, and the pricing arithmetic must be present
    # so the $1,000 total is checkable rather than asserted.
    lowered = line.lower()
    for banned in ("gambling", "betting", "casino", "trading", "interest"):
        if banned in lowered:
            raise ValueError(f"playbook must not mention {banned}")
    for required in ("Days 1-2", "Days 3-5", "Days 6-7", "$250", "$1,000"):
        if required not in line:
            raise ValueError(f"playbook must include {required!r}")


def main() -> None:
    validate(ENTRY)
    # Honor the runner's output directory when set, falling back to the
    # current directory for a plain local run.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    expected = (ENTRY + "\n").encode("utf-8")
    entry_path.write_bytes(expected)
    # Read back and compare byte-for-byte so a truncated or altered
    # write fails loudly instead of silently shipping a bad entry.
    if entry_path.read_bytes() != expected:
        raise RuntimeError("entry.txt read-back did not match the playbook")
    print(ENTRY)


if __name__ == "__main__":
    main()
