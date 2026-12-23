"""JSON command line: python -m qchack_2021_challenge_qpu metadata | <algorithm> [argument ...], each argument read as JSON."""

from __future__ import annotations

import json
import sys

from . import adapter

USAGE = "usage: metadata | " + " | ".join(f"{name} [argument ...]" for name in adapter.ALGORITHMS)


def main(argv: list[str]) -> int:
    if argv == ["metadata"]:
        result = adapter.quantumlib_metadata()
    elif argv[:1] and argv[0] in adapter.ALGORITHMS:
        try:
            result = getattr(adapter, argv[0])(*(json.loads(a) for a in argv[1:]))
        except (ValueError, TypeError) as error:
            print(json.dumps({"error": str(error)}))
            return 2
    else:
        print(json.dumps({"error": USAGE}))
        return 2
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
