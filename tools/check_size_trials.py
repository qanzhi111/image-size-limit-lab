"""Report the first recorded encode that fits an integer byte limit."""

import argparse
import csv
from collections import defaultdict
from pathlib import Path


def positive_integer(value):
    number = int(value)
    if number < 1:
        raise ValueError("expected a positive integer")
    return number


def read_trials(path):
    groups = defaultdict(list)
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.DictReader(source)
        required = {"scenario", "file", "quality", "bytes"}
        if not required.issubset(rows.fieldnames or ()):
            raise ValueError("CSV must contain scenario, file, quality and bytes")
        for row_number, row in enumerate(rows, start=2):
            try:
                scenario, name = row["scenario"].strip(), row["file"].strip()
                if not scenario or not name:
                    raise ValueError("blank scenario or file name")
                groups[scenario, name].append(
                    (row["quality"].strip(), positive_integer(row["bytes"]))
                )
            except (ValueError, TypeError, AttributeError) as error:
                raise ValueError(f"invalid CSV row {row_number}: {error}") from error
    if not groups:
        raise ValueError("CSV contains no encoding attempts")
    return groups


def main():
    default_data = Path(__file__).resolve().parents[1] / "data" / "encoding-attempts.csv"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", type=Path, default=default_data)
    parser.add_argument("--limit", type=positive_integer, default=100000)
    args = parser.parse_args()
    try:
        groups = read_trials(args.csv)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    for (scenario, name), trials in groups.items():
        qualifying = next(
            ((i, size, quality) for i, (quality, size) in enumerate(trials, start=1)
             if size <= args.limit),
            None,
        )
        prefix = f"{scenario} / {name}"
        if qualifying is None:
            print(f"{prefix}: no recorded attempt meets {args.limit:,} bytes")
            continue
        index, size, quality = qualifying
        setting = f"quality {quality}" if quality else "no quality setting"
        print(f"{prefix}: {size:,} bytes ({setting}, attempt {index})")


if __name__ == "__main__":
    main()
