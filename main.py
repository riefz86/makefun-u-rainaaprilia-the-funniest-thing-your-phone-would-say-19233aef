#!/usr/bin/env python3
"""The funniest thing your phone would say.

One line, in the phone's own voice: it has watched its owner tell three
different people "going to bed now", it is 3 a.m., its battery is at 4%,
and the phone is the only one here who actually believed the owner.
One clear idea: the phone believed the lie its owner told everyone else.
"""

import os

ENTRY = "You've told three people 'going to bed now.' It's 3 a.m., I'm at 4%, and I'm the only one here who actually believed you."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
