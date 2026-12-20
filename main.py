"""Emit one mom-text one-liner for the make.fun competition.

The joke: a mom who just learned to text treats the thread like a
landline call -- shouting to be heard, signing off formally, and
announcing that she is hanging up.
"""

import os

# The entry itself, kept under the 120-character gate.
MOM_TEXT = (
    "HELLO?? CAN YOU HEAR ME? IT'S MOM. OK I HAVE TO GO, "
    "YOU'RE BREAKING UP. LOVE, MOM (HANGING UP NOW, BYE)"
)

GATE_LIMIT = 120


def deliver() -> None:
    """Write the line to entry.txt inside the output directory."""
    if not 1 <= len(MOM_TEXT) <= GATE_LIMIT:
        raise ValueError(f"entry is {len(MOM_TEXT)} chars, gate is {GATE_LIMIT}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(MOM_TEXT)
    print(f"wrote {len(MOM_TEXT)} characters")


if __name__ == "__main__":
    deliver()
