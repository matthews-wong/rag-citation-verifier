"""Run the verifier over fixtures/cases.json and print a result table.

Fixture data written for this repo: the table says how the verifier behaves on
these cases, not how it performs on real model output.
"""

import json
import sys
from pathlib import Path

from citecheck import verify

FIXTURE = Path(__file__).resolve().parent.parent / "fixtures" / "cases.json"


def main() -> int:
    data = json.loads(FIXTURE.read_text())
    cases = data["cases"]
    wrong = 0
    for n, case in enumerate(cases, 1):
        got = [issue.kind for issue in verify(case["answer"], data["chunks"])]
        ok = got == case["expect"]
        wrong += not ok
        print(f"case {n}: {'ok  ' if ok else 'FAIL'} expected={case['expect']} got={got}")
    print(f"{len(cases) - wrong}/{len(cases)} fixture cases match")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
