#!/usr/bin/env python3
"""One-line forecast for 2027: Bitcoin and AI agents."""

import os

LINE = (
    "62% by 31 Dec 2027: AI agents pay API bills in USDC, x402 volume "
    "passes $100m a month, and BTC stays savings they rarely spend "
    "because invoices come in dollars."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
