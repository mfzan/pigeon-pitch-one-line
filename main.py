#!/usr/bin/env python3
"""Pigeon Pitch, One Line — make.fun entry.

Writes a single-line elevator pitch, spoken by a city pigeon to
investors, for its startup: a breadcrumb-delivery subscription.
The pigeon is the founder and its own first customer.
"""

import os
import sys

# The pitch: problem (seagulls steal our crumbs), solution (CrumbDrop,
# a breadcrumb subscription delivered by pigeons, for pigeons),
# proof (the founder is customer number one), ask ($50K) — closed with
# the one promise only a pigeon can make.
ENTRY = (
    "Seagulls steal 40% of our crumbs. "
    "CrumbDrop is a breadcrumb subscription, delivered by pigeons, "
    "for pigeons \u2014 I'm customer number one. "
    "Give me $50K and I'll never poop on your car again."
)


def main() -> int:
    os.umask(0o022)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # The grader collects outputs as another user: the file must be
    # world-readable (0644). Never chmod the grader-provided directory.
    os.chmod(entry_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
