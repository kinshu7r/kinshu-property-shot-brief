# Plan a real estate reel with Property Shot Brief

Turn confirmed property facts and available footage into a timed shot list for a listing reel. Use it before handing footage to an editor or scheduling pickup shots.

## Install in Claude

1. Download [kinshu-property-shot-brief.zip](https://github.com/kinshu7r/kinshu-property-shot-brief/releases/download/v1.0.0/kinshu-property-shot-brief.zip) from [release v1.0.0](https://github.com/kinshu7r/kinshu-property-shot-brief/releases/tag/v1.0.0).
2. In Claude, open **Plugins → Add → Upload plugin** and select the ZIP. If your sidebar shows **Customize**, open **Customize → Skills → + → Create skill → Upload a skill**. Follow the [Claude upload guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) for your interface.
3. Enable the skill and try this prompt:

   > Use Property Shot Brief. Plan a listing reel from these shots and confirmed property facts. Give me the timeline, a pickup list, and the claims I need to verify.

## Run locally

From the repository root, run the included example with Python 3.10 or newer:

```sh
python3 scripts/run.py example.json
python3 check.py
```

The command prints JSON. Compare the output with [expected.json](expected.json). Invalid input exits with code 2.

## Read the brief

The [example](example.json) schedules a four-second exterior shot followed by a five-second balcony shot. The exterior footage is on hand. The balcony entry runs from 0:04 to 0:09 and flags missing footage plus two unverified claims. The nine-second runtime still includes that planned shot, so treat the timeline as a plan and resolve the flags before handing it off.

| Input | What to enter |
| --- | --- |
| `shots` | Ordered shot entries with a unique `id`, positive whole `seconds`, and a list of claim IDs. |
| `footage` | IDs for shots with usable footage on hand. |
| `claims` | Claim IDs mapped to `true` for verified claims or `false` for unverified claims. Any referenced ID missing from this map is flagged. |

For a real listing, ask the agent to confirm flagged claims and use the missing-footage flags to plan pickups or alternate shots.
