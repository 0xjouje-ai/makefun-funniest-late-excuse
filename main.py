# Funniest Late Excuse: One Sentence, Judged — make.fun bounty entry.
# The program writes one line to /output/entry.txt: the funniest excuse
# for arriving late to a meeting, in a single sentence. A pigeon hijacks
# the commuter's umbrella, flies them to the wrong building, and charges
# breadcrumbs for the ride back — absurd cause, concrete detail, twist
# payoff at the end, no stock reason (traffic, alarm, oversleeping).
import os
from pathlib import Path

LINE = "Sorry I'm late — a pigeon hijacked my umbrella, flew me to the wrong building, and charged me three breadcrumbs for the ride back."

# The gate only accepts UTF-8 text of 1 to 199 characters, not only
# whitespace: refuse to write anything that would fail it.
if len(LINE) < 1 or len(LINE) > 199 or LINE.strip() == "" or "\n" in LINE:
    raise SystemExit(f"entry line fails the gate: {len(LINE)} characters")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
