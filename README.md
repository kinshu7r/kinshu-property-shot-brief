# Property Shot Brief

Turn confirmed property facts and available footage into a shot-by-shot listing reel brief.

## Run locally

Requires Python 3.10 or newer. No external packages or accounts are required.

```sh
python3 scripts/run.py example.json
python3 check.py
```

The command prints JSON to standard output. Use `example.json` as an input template and compare
its results with `expected.json`. Invalid input exits with code 2.

## Input and interpretation

Supply a list of shots with unique IDs, positive whole seconds, and claim IDs. Claims map to a boolean for whether they are verified. Footage lists available shot IDs. Output follows the input shot order. A missing or unverified claim blocks that shot independently of footage availability.

## Use in Claude

Upload the matching ZIP as a custom skill, then enable it. Use the prompt in SKILL.md.
