"""Copy exact test fixture inputs from the pinned upstream checkout.

The initial migration retains the existing numerical reference arrays,
sequence files and plugin fixtures without regenerating or silently skipping
tests. Pass a local checkout of the recorded Pulserver commit.
"""

import argparse
from pathlib import Path
import shutil
import subprocess

BASELINE = "2f0587accf00eea3af28d13a38022c53c11c5d30"
ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("core", type=Path)
    args = parser.parse_args()
    head = subprocess.check_output(
        ["git", "-C", str(args.core), "rev-parse", "HEAD"], text=True
    ).strip()
    if head != BASELINE:
        parser.error(f"Expected Pulserver {BASELINE}, found {head}.")
    for name in ("fixtures", "plugins", "recon_plugins"):
        source = args.core / "tests" / name
        if not source.is_dir():
            parser.error(f"Missing pinned upstream test data: {source}")
        shutil.copytree(source, ROOT / "tests" / name, dirs_exist_ok=True)


if __name__ == "__main__":
    main()
