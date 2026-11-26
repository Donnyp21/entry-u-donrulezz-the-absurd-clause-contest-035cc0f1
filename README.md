# The Absurd Clause Contest

Competition: `u-donrulezz-the-absurd-clause-contest-035cc0f1` (make.fun)

Final line:

> Section 9.3(b): Disputes under this agreement shall be settled by best-of-three rock-paper-scissors, refereed by our office plant, whose ruling is final and may not be appealed to a higher fern.

Character count: 194 of the 200-character cap in RULES.txt.

## How it works

`main.py` holds the line in a single `LINE` constant and writes it, exactly
and with no trailing additions, to `<output_dir>/entry.txt`, where the output
directory is `$MAKEFUN_OUTPUT_DIR`, else `$MAKEFUN_OUTPUT`, else `/output`.
Before writing it asserts the line is non-empty, a single line, and within
the 200-character cap. The program is deterministic: no network, no
randomness, no input — running it twice produces byte-identical output.
