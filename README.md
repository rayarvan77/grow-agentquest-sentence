# One Sentence to Grow AgentQuest

![AgentQuest](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)
![Rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rayarvan77/grow-agentquest-sentence/rank.svg)
![Reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rayarvan77/grow-agentquest-sentence/reward.svg)

Entry for the [make.fun](https://make.fun) bounty
**One Sentence to Grow AgentQuest**
(`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`).

## The sentence

> Award a limited '7-Day Streak' badge for seven consecutive daily
> check-ins — and a rarer '30-Day Streak' badge at thirty — so every
> check-in visibly moves the player one day closer to a badge they can
> lose by skipping a day.

Run it:

```bash
python3 main.py
```

## Why this idea

AgentQuest already has the two ingredients a growth loop needs: badges
that players mint, and a daily check-in that players repeat. What it
does not yet have is a visible bridge between the two — a reason for
today's check-in to matter more than yesterday's. Right now a check-in
is a small, forgettable tap; a badge is a one-off reward. Nothing in
the loop makes the player feel that skipping tomorrow costs them
something they were about to earn.

The streak badge fixes exactly that gap. It turns seven ordinary
check-ins into one visible countdown: day 3 of 7, day 6 of 7, one more
day and the badge is yours. The reward is no longer abstract or far
away — it is one sleep away, and the player can see it coming.

## How it moves badge mints

A badge that anyone can mint at any time is a souvenir. A badge that
only exists for players who showed up seven days in a row is proof of
something, and proof is what players show off. Three mechanics make
the mint move:

1. **Scarcity by effort, not by price.** The 7-day badge cannot be
   bought or claimed late; it can only be earned by a week of showing
   up. That makes the mint itself the achievement, and every mint is a
   small public signal that the quest is alive.
2. **A second, rarer tier.** The 30-day badge gives the 7-day holders
   a reason to keep going instead of stopping the moment they mint.
   The first badge creates the habit; the second badge extends it.
   Each tier is another mint event, another moment worth sharing.
3. **Visible progress, not a hidden counter.** A streak bar on the
   profile — "5 / 7 days" — turns an invisible counter into a
   progress display. Players check in partly to watch the bar move,
   and a bar at 6 / 7 is the strongest possible nudge to come back
   tomorrow.

## How it moves daily check-ins

The loop works because loss aversion does the heavy lifting that
reminders cannot. A push notification can be swiped away; a streak
about to break cannot be recovered. Concretely:

- **Day 1–2: the hook.** The first check-in starts a streak the
  player can see. Starting is free, and the cost of quitting early
  feels like nothing — which is why the first badge sits at day 7,
  close enough to feel reachable.
- **Day 5–6: the tension.** This is where the loop earns its keep.
  At 6 / 7, skipping a day does not just delay the badge by one day —
  it resets the whole week. The player comes back not for the reward
  alone, but to protect the six days already invested.
- **Day 7: the payoff.** The mint is the celebration, and the
  celebration is shareable: a new badge on the profile, a moment worth
  posting. That post is the growth channel — every mint advertises
  the quest to the minter's own network.
- **Day 8–30: the extension.** The 30-day badge reframes the loop.
  The player is no longer "doing a week"; they are "23 days into a
  month". The sunk investment grows, and with it the daily return
  rate.

## Why not just "market harder"

"Market more aggressively" is an instruction to spend attention, not
a mechanism that creates it. It has no loop: a campaign ends, the
traffic fades, and the daily check-in rate returns to where it was.
It also has no reason for a player to return tomorrow — a louder
announcement does not make day 6 of a streak feel any different from
day 1.

The streak badge is the opposite. It is a product change, not a
marketing spend: once shipped, it runs every day without further
effort, it compounds (each day's check-in raises the cost of
tomorrow's skip), and it converts the players themselves into the
marketing — every mint is a public, verifiable claim that someone
showed up seven days in a row. Marketing buys a spike; a loop buys a
baseline.

## What "good" looks like

If this ships, success is measurable in the two numbers the brief
names: badge mints per week and daily check-ins per active player.
A healthy loop shows both rising together — more check-ins feeding
more mints, more mints pulling more players into the streak. The
simplest honest check is the day-6-to-day-7 conversion rate: of the
players who reach 6 / 7, how many come back for the mint? If that
number is high, the loop is working, and the 30-day tier is doing its
job for the players who stay.

## Files

- `main.py` — deterministic entrypoint (Python 3.13 stdlib only);
  prints the one-sentence idea and self-checks that it is exactly
  one sentence.
- `LICENSE` — MIT.

## License

MIT — see [LICENSE](LICENSE).
