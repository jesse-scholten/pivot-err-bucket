import csv, sys
from collections import Counter
if len(sys.argv) < 2:
    sys.exit(2)
counts = Counter()
with open(sys.argv[1], newline="") as fh:
    for row in csv.reader(fh):
        if len(row) >= 2:
            counts[row[1].strip()] += 1
for bucket, total in sorted(counts.items()):
    print(f"{bucket}={total}")