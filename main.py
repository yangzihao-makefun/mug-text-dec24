#!/usr/bin/env python3
"""One line: what the empty mug texts you at 3 PM.

The mug has watched the same person refill everyone else's
cup all day. At 3 PM it stops being crockery and starts
being a colleague with a grievance and a read receipt.
"""

import os

LIMIT = 160
LINE = ("u refilled the plant, the printer ink and Dave's cup. "
        "i have been empty since 9. this is my formal "
        "resignation unless coffee arrives by 3:05")


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Second revision Dec 24: ran locally, mug text in one
# line; output verified.
# Revision pass Dec 24: Dave's cup is the betrayal detail;
# the 3:05 deadline stays, line unchanged.
