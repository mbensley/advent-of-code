# Timings: Part A: 7:00 / Part B: 2:30
import argparse
import math
from collections import Counter
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument(
    "-f",
    "--file",
    type=Path,
    default=Path(__file__).with_name("input.txt"),
    help="Path to the input file (default: input.txt)",
)
args = parser.parse_args()

vals = map(int, args.file.read_text().split())
counts = Counter(vals).most_common()

# Part A: Product of 3 most common elements
part_a = math.prod(x for x, _ in counts[:3])

# Part B: Product of 3 least common elements
part_b = math.prod(x for x, _ in counts[-3:])

print(f"Part A: {part_a}")
print(f"Part B: {part_b}")
