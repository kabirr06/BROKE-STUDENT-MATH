# Broke Student Math: growth plan (written Dec 9, 2026, 6:30am ET)

## What the data says (Dec 8–9)
- Total ~360 views, 26 subs (+0). The 6 Dec 8 Shorts stalled after their first test (paycheck 111, coffee 58, raise 44, min payment 38, subs 24, loans 20).
- **Stayed to watch is 8–21%** on every Short (paycheck 13.6%, loans 7.7%, coffee 18.7%, raise 20.8%, compound 11.8%, min wage 13.6%). Healthy Shorts sit around 60–70%+.
  YouTube only pushes a Short to more people after its first small test audience stays. At under 20% it stops at ~10–100 views.
- **Cause:** the opening 1–2 seconds are a static, dark frame with a plain statement ("$20 an hour, full time.") and no payoff number or question. Nothing moves until the narration builds.
- Traffic: almost all from the Shorts feed. Search, suggested videos and the channel page are still tiny.

## Changes already made
- Added a hook card to the first 2 seconds (tools/hook.py). It shows a big payoff number plus a question ("$30,000 car = $36,103 / Where does the extra $6,103 go?"). It is on screen from frame 0 and pops in.
- Re-uploaded 5 Shorts with the hook card and set the originals to private (not deleted):
  - Today: hourly→salary (2pm), rule of 72 (4:30pm), car loan (7pm).
  - Tomorrow: lunch (2pm), student-loan interest (4:30pm).
  - "$124 to spend $100" (Dec 10, 7pm) is still the old version.
- Each re-upload got a related-video link to a top Short.

## Plan to reach +1,000 views and +10 subs by Fri Dec 11
1. **Hook every remaining Short (most important).** Run tools/hook.py on all queued Shorts (bsm18–bsm36) and swap the uploads before they publish. Target stayed-to-watch above 40%.
2. **Compare results.** After 24h, set the stayed-to-watch numbers of the 5 hooked Shorts against the 12 unhooked ones. If they're clearly better, bake the hook into the engine (engine/page.html) so every new render has it.
3. **Keep posting 3 a day.** Each new Short gets a fresh test audience, so 3 a day ≈ 30–300 views a day even before the hook improves.
4. **Do more of the paycheck format.** "$X an hour → where it goes" got the most views. Make a series: $15/hr, $25/hr, minimum wage in your state, and "$X salary" takes.
5. **Hold comments policy-safe.** Reply to every real comment within a few hours. Never use sub4sub, bought views, bots, or spam on other channels.
6. **Use the community tab.** Post the winning poll topic as a Short within 48 hours and tell voters it's up.
7. **Add a subscribe nudge.** Put a 1-second end card on new renders ("Follow for the math on your paycheck"). It's allowed and has no monetisation risk.

## Realistic outlook
- +1,000 views by Friday is reachable only if the hook raises stayed-to-watch. At the current ~15%, expect ~300–500 more views by Friday.
- Subscribers follow reach. +10 by Friday needs roughly 2,000–3,000 views at typical rates (0.3–0.5%), so it's a stretch.
- The month goal (20k views / 100 subs) needs one or more Shorts to break out. That only happens with stayed-to-watch above ~50%.
