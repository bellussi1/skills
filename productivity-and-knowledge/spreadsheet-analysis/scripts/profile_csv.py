"""Report structural issues without printing cell values. Python 3.10+."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def profile(path, key):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        headers = next(rows, [])
        if not headers or len(set(headers)) != len(headers) or any(not h.strip() for h in headers):
            raise ValueError("Expected unique, nonempty headers")
        if key not in headers:
            raise ValueError("Key column missing")
        index = headers.index(key)
        blanks = Counter()
        keys = Counter()
        malformed = []
        total = 0
        for total, row in enumerate(rows, 1):
            if len(row) != len(headers):
                malformed.append(total + 1)
                continue
            for column, value in zip(headers, row):
                if not value.strip():
                    blanks[column] += 1
            if row[index].strip():
                keys[row[index].strip()] += 1
        return dict(records=total, malformed_records=malformed, blanks=dict(blanks),
                    repeated_keys=sum(count > 1 for count in keys.values()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--key", required=True)
    args = parser.parse_args()
    print(json.dumps(profile(args.path, args.key), indent=2))
