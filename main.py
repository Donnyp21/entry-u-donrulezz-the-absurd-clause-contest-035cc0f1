"""Entry for make.fun competition
u-donrulezz-the-absurd-clause-contest-035cc0f1
(The Absurd Clause Contest).

Writes exactly one absurd terms-of-service clause (at most 200 characters,
per RULES.txt) to <output_dir>/entry.txt. Deterministic: no network, no
randomness.
"""

import os

# Construction: the clause wears full legal dress - a numbered subsection,
# "shall" language, finality wording - while its content quietly replaces
# arbitration with a playground game refereed by office greenery. The
# escalation is in the last phrase: an appeal process exists, it just tops
# out at "a higher fern", which implies an entire judiciary of plants above
# the referee. The drier the legalese, the funnier the payload.
# REVISION (v2): v1 was a broad IP-grab gag (a license to your dreams).
# v2 is a full rewrite as a dispute-resolution clause with a section number
# and procedural detail, so it reads like something genuinely buried on
# page 40 of a real agreement.
LINE = (
    "Section 9.3(b): Disputes under this agreement shall be settled by "
    "best-of-three rock-paper-scissors, refereed by our office plant, whose "
    "ruling is final and may not be appealed to a higher fern."
)

MAX_CHARS = 200


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
