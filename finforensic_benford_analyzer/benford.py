"""Benford's law first-digit diagnostics."""

from __future__ import annotations

import math

EXPECTED = {d: math.log10(1 + 1 / d) for d in range(1, 10)}

def analyze(rows, threshold=0.015):
    values = [abs(float(r.get("amount", 0))) for r in rows]
    values = [v for v in values if v >= 1]
    if not values:
        return {"summary": "no usable values", "observed": {}, "mad": None}
    observed = {}
    for d in range(1, 10):
        count = sum(int(str(int(v))[0]) == d for v in values if str(int(v))[0].isdigit())
        observed[d] = round(count / len(values), 4)
    mad = round(sum(abs(observed[d] - EXPECTED[d]) for d in range(1, 10)) / 9, 5)
    return {"summary": "mean absolute deviation", "observed": observed,
            "expected": {d: round(v, 4) for d, v in EXPECTED.items()},
            "mad": mad, "needs_review": mad > threshold}
