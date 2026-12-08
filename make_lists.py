# Generates the IO tests for "Front of the Line".
# Every test inserts the same number of values (M), but the starting list
# gets longer, so a solution that uses insert(0, ...) gets slower each test.
import os
import random

SIZES = [1000, 10000, 100000, 250000, 500000, 1000000]  # starting list size N per test
M = 10000                                              # inserts per test (kept the same)
FOLDER = "tests"                                       # change to match your repo layout

random.seed(2026)
os.makedirs(FOLDER, exist_ok=True)

for test_num, n in enumerate(SIZES, start=1):
    values = [random.randint(1, 100) for _ in range(M)]

    with open(os.path.join(FOLDER, f"{test_num}.in"), "w") as f:
        f.write(f"{n}\n{M}\n")
        f.write("\n".join(str(v) for v in values) + "\n")

    # The last value inserted ends up at the front; the length is N + M.
    with open(os.path.join(FOLDER, f"{test_num}.out"), "w") as f:
        f.write(f"{values[-1]}\n{n + M}\n")

print(f"Wrote {len(SIZES)} tests to {FOLDER}/")