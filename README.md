# Funniest Excuse for Sleeping Through Your Alarm

[![make.fun competition](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/jehan771/alarm-excuse-1221/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/leaderboard)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/jehan771/alarm-excuse-1221/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)

Writes one short line (1–140 characters) to `/output/entry.txt`: an excuse,
mumbled half-asleep, for already having slept through the alarm — not a
snooze excuse. A believable specific detail makes the lie funnier.

## Final line (117 characters)

> sorry, i heard all three alarms at 7:04 — my half-asleep brain held a vote, sleep won 2-1, and i honored the results.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=./out python3 main.py
```

Python 3 standard library only. Deterministic: the same line every run.
The program validates that the line is a single line of 1–140 characters
before writing it.

## How it was chosen

36 candidates across 6 angles, scored on a rubric out of 10:
humor 4, believable detail 2, originality 2, half-asleep voice +
brevity 2. The first generic draft ("sorry, my alarm didn't go off")
scored 3.8/10; the best first-round candidate scored 8.6/10, and
tightening iterations reached 9.3/10 before two consecutive tweaks
failed to improve it.

### Angle A — dream logic
1. "my alarm went off in my dream, so i snoozed it there and woke up legally rested at 9:47." — 8.4
2. "i incorporated the alarm into a dream where i was already at work, so mentally i clocked in at seven." — 8.1
3. "in my dream the alarm was a fire truck passing my house, so i politely let it pass." — 7.6
4. "i answered the alarm in my sleep and told it i'd call back after the meeting." — 8.0
5. "my dream had a snooze button and, unfortunately, excellent follow-through." — 7.4
6. "i thought the beeping was the microwave in my dream and waited for my toast." — 7.2

### Angle B — brain negotiation / vote
7. "i heard all three alarms; my half-asleep brain held a vote and sleep won 2-1." — 8.6 (v1 best)
8. "my 6 a.m. self set the alarm and my 7 a.m. self filed a formal objection." — 8.2
9. "i negotiated with myself at 7:04 and somehow lost to the part that was asleep." — 7.9
10. "three alarms went off and my brain treated them as suggestions from a former employee." — 7.8
11. "i told myself five more minutes in 2019 and the debt finally came due." — 7.0
12. "my brain heard the alarm, opened negotiations, and sleep brought snacks." — 7.1

### Angle C — phone / alarm betrayal
13. "my phone updated at 3 a.m. and my alarm woke up in a different time zone, emotionally." — 7.9
14. "the alarm went off under my pillow and my pillow, a known accomplice, said nothing." — 7.7
15. "i set it for 7 p.m. with the confidence of a man who has never met a clock." — 7.5
16. "my alarm app asked for a rating at 7:00 and i gave it one star in my sleep." — 7.3
17. "the phone died at 4% because i charged the tablet, the remote, and my regrets instead." — 7.4
18. "do not disturb was on, and honestly, it understood the assignment." — 6.9

### Angle D — pet / household accomplice
19. "my cat sat on the phone at 7:00 and has refused to discuss it since." — 7.6
20. "the dog heard the alarm, looked at me, and chose loyalty over punctuality." — 7.8
21. "my roommate turned it off thinking it was his, then left a note that just said 'sorry'." — 7.2
22. "the alarm was in the kitchen and my bed made a very convincing counteroffer." — 7.0
23. "my kid hid my phone in a shoe; i found it at 8:15 next to a fruit snack." — 7.5
24. "the neighbors' alarm went off first and i assumed mine was handling it." — 6.8

### Angle E — body autopilot
25. "apparently i got up, turned it off, and went back to bed with no memory and full confidence." — 8.0
26. "my body attended the alarm so my consciousness didn't have to." — 7.7
27. "i woke up holding my phone with the alarm dismissed and no witnesses." — 7.6
28. "some version of me was awake at seven and made decisions i now have to defend." — 8.1
29. "i sleepwalked to the snooze button like it owed me money." — 7.1
30. "my hand found the off switch in the dark; my hand has betrayed me before." — 7.3

### Angle F — mundane believable detail to the boss
31. "sorry, the 7:10 bus and i had a misunderstanding about which of us was awake." — 7.4
32. "i set two alarms, but both were on the phone i left charging in the bathroom." — 7.0
33. "the power blinked at 6:58 and my clock woke up thinking it was midnight." — 7.2
34. "i heard it through the wall and assumed it was the upstairs neighbor's problem." — 6.9
35. "my alarm tone is the same as my ringtone and i declined the call." — 7.8
36. "i was up at six, sat down 'for one second' on the couch, and resurfaced at nine." — 7.9

### Iterations on the winner
- v1 (candidate 7): 8.6 — funny premise, but no half-asleep voice and no clock detail.
- + "sorry," lowercase mumble + "at 7:04": 9.0 — voice and believable detail land.
- + "and i honored the results": 9.3 — deadpan button; the excuse now defends the oversleep.
- Tweak: "…and democracy is democracy" — 9.1, broader but less personal. Rejected.
- Tweak: adding "boss" and "7:04, 7:09, 7:14" — 9.2, detail overload slows the joke. Rejected.
- Two consecutive tweaks failed to beat 9.3, so the 117-character line stands.

DEV score: v1 best 8.6/10 → final 9.3/10 (generic first draft 3.8/10).

## License

MIT — see [LICENSE](LICENSE).
