"""Run ONCE against the legacy code to record the golden master files."""
import os
from tests.golden_master import GOLDEN_DIR, SEEDS, play

os.makedirs(GOLDEN_DIR, exist_ok=True)
for seed in SEEDS:
    with open(os.path.join(GOLDEN_DIR, "seed_%02d.txt" % seed), "w") as f:
        f.write(play(seed))
print("recorded", len(SEEDS), "golden files")
