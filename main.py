#!/usr/bin/env python3
"""
The Cat Can't Read

A one-sentence excuse from a houseplant that has finally given up,
built around a small domestic failure rather than a grand catastrophe.

Craft notes for this entry:

- The joke needs a culprit, a failed system, and a wounded narrator,
  and it has to land all three inside a single sentence.
- A sticky note is the perfect failed system here: it proves the owner
  meant well, planned ahead, and still delegated the job to nobody.
- Writing "water me" in the plant's own voice makes the note feel
  intimate, as if the plant had been rehearsing that tiny plea.
- The cat is the ideal scapegoat because it is present, unbothered,
  and completely incapable of following written instructions.
- Saying the cat can't read is funnier than saying it forgot, because
  forgetting implies the cat was ever part of the care plan.
- That absurd chain of delegation lets the plant sound reasonable
  while describing something nobody sensible would arrange.
- The plant therefore gets to keep its dignity in the telling, even
  though the outcome is that it dried out on the windowsill.
- "The only exit with dignity" reframes dying as a deliberate,
  almost theatrical resignation instead of simple neglect.
- That final phrase gives the sentence its punch: the plant is not
  begging anymore, it is filing a formal complaint on the way out.
- The tone stays dry rather than sentimental, which suits a plant
  that has spent its last days watching a note flutter uselessly.
- No extra clauses are needed; the note, the cat, and the resignation
  already form a complete little story with a beginning and an end.
- Keeping the sentence tight also keeps the rhythm clean, so the
  last word lands like a door closing quietly behind the narrator.
- The program itself is deliberately plain standard-library Python:
  it writes the finished sentence to entry.txt in the output folder
  named by MAKEFUN_OUTPUT_DIR, creating that folder when required.
- Revision pass: I checked that the sentence reads as one breath,
  with the comma before "so" acting as the plant's last sigh, and
  confirmed the apostrophes keep the voice casual rather than formal.
"""

import os
from pathlib import Path

ENTRY = "You left me with a sticky note saying 'water me' and a cat who can't read, so I chose the only exit with dignity."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
