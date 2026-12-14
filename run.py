"""Turn confirmed property facts and available footage into a shot-by-shot listing reel brief."""
import argparse
import json
from pathlib import Path

def run(data):
    claims = data["claims"]
    if any(type(value) is not bool for value in claims.values()):
        raise ValueError("claim flags must be true or false")
    footage = set(data["footage"])
    seen = set()
    timeline = []
    total = 0
    for shot in data["shots"]:
        shot_id, seconds = shot["id"], shot["seconds"]
        if not isinstance(shot_id, str) or not shot_id.strip() or shot_id in seen:
            raise ValueError("shot IDs must be nonblank and unique")
        if type(seconds) is not int or seconds <= 0:
            raise ValueError("seconds must be a positive integer")
        seen.add(shot_id)
        blocked = sorted({claim for claim in shot["claims"] if claims.get(claim) is not True})
        timeline.append({"id": shot_id, "start": total, "end": total + seconds,
                         "missing_footage": shot_id not in footage, "unverified_claims": blocked})
        total += seconds
    return {"runtime_seconds": total, "timeline": timeline}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 JSON input")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("input must be a JSON object")
        result = run(payload)
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as error:
        parser.exit(2, f"Invalid input: {error}\n")


if __name__ == "__main__":
    main()
