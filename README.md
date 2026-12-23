# Empty Mug, 3 PM: One Text, 160 Characters
[![make.fun](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/katsumitasachiko-afk/emptymug-20261223/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/katsumitasachiko-afk/emptymug-20261223/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

**Angle:** Desk-Edge Roll Threat.

**Mechanism:** A thirsty mug gives its owner until four, then threatens to roll over to the one coworker who treats refills as a standing appointment.

## Judge alignment

- **Criterion 1:** “3 PM. Your coffee mug. Empty since 11. Inching to the desk edge. Refill me by 4” establishes the sender, setting, and afternoon refill request.
- **Criterion 2:** “I roll off to Nina's. Her refills are a recurring meeting.” gives the mug a physical exit and a very office-specific reason to take it.
- **Criteria 3–5:** The mug tracks how long it's been dry, makes one dramatic threat, and leaves the familiar office phrase at the end.

## Entry

"3 PM. Your coffee mug. Empty since 11. Inching to the desk edge. Refill me by 4 or I roll off to Nina's. Her refills are a recurring meeting."

## Run and verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/emptymug-out python3 main.py
wc -c -l /tmp/emptymug-out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the script writes `/output/entry.txt`.

| Check | Measured result |
|---|---:|
| Characters including LF (Python) | 142 |
| Bytes (`wc -c`) | 142 |
| Lines (`wc -l`) | 1 |
| Trailing LF bytes | 1 |
| ASCII, with printable nonblank body | Yes |
| Output mode (`stat`) | `0644` |
