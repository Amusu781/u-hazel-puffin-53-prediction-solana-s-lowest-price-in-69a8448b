"""Prediction: Solana's lowest price in the next 24 hours.

The call: $56.20, the 61.8% retrace of the $52.00-$63.00 bounce.
SOL crashed from ~$72.50 (1 Dec) to a $52.00 flush low on 4 Dec, then
bounced to $63.00 on 6 Dec. The bounce spans $11.00, so a 61.8%
retrace gives $63.00 - 0.618 * $11.00 = $63.00 - $6.80 = $56.20.
That sits just under the 5-6 Dec shelf ($56.49 low on 6 Dec,
$56.63 close on 5 Dec); breaking the $58.68 two-day shelf targets
it. At $59.81 the call is -6.0%, well inside recent daily ranges.
"""

import os
import shutil  # clearing the output dir only, never the dir itself

TEXT = (
    "$56.20: SOL's lowest in the next 24h — the 61.8% retrace of the "
    "$52.00–$63.00 bounce, breaking the $58.68 two-day shelf into the "
    "$56.49–$56.63 December shelf."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUT") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(TEXT) <= 180, "entry must be 1-180 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
