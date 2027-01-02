# BSM growth playbook (owner: Claude, approved by Kabir Dec 20 2026: "complete power until I stop you")
Goal by Jan 31 2027: 3+ Shorts >10K views, 300-500 subs, 100K+ monthly views. Next milestone 500 subs.
## Hard rules (monetisation safety)
- Real, cited figures only; label assumptions on screen/description. Independent fact-check before upload.
- No bought views/subs, sub4sub, reuploaded clips, misleading titles, impersonation, real people's photos.
- Not made for kids; AI/altered-content = No (voice is TTS, disclosed in description); description footer:
  "Education and entertainment only. Narrated with a computer-generated voice. Animation is original and made for this channel."
- POSTING TIMES (Kabir, Dec 27): YouTube slots are 12:00 ET and 20:00 ET (audience 67% US; 12:00 ET = 9am PT / 5pm UK / 10:30pm IST, 20:00 ET = US prime time coast to coast). Studio schedules in the BROWSER's time zone: while Kabir is in India (GMT+5:30) enter 22:30 IST same day and 06:30 IST next day.
- TIKTOK CATCH-UP (Kabir, Dec 27): TikTok is blocked in India; Kabir is back Jan 21. Every Short posted to YT/IG meanwhile goes on the backlog list notes/tiktok_backlog.md (name, file, caption, YT views). From Jan 21: TikTok 4/day (2 new + 2 backlog) until clear; skip expired holiday/date-bound ones; post backlog in order of YT+IG views. Then back to 2/day.
- CROSS-POST EVERY SHORT (Kabir, Dec 21): every Short that goes on YouTube also goes on TikTok (@br0kestudentmath) and Instagram (@brokestudentmath) the same day, same caption facts + sources. Needs Chrome; a run without Chrome must flag the Shorts it could not cross-post.
- Max 2 public Shorts/day (Kabir overrode to 7 on Dec 21); famous-paycheck format only (generic tips set Private Dec 20).
## Format that works (data): Clark 894 views vs 3-20 for tips
- tools/make_specs17.py pattern: mk(name, n, 'black-gold', hook, items, foot, i); 5 beats; hook = name + one shocking number;
  voice am_adam, speed 1.08, gap .5, pause .62, stop .45, "|" = reveal pause. end() line teases series + asks for names.
- Pipeline: push voice -> Action "Voiceovers" (don't push while it runs) -> tools/tighten.py NAME -> tools/retime.py specs/NAME.json
  -> tools/render.py -> two-pass ffmpeg speed<=1.1x, ~3.1MB (see batch 16/17 commands) -> /home/claude/upNN/.
- Check stills: big label must fit one line (<= ~10 chars).
## Conversion
- Pin a comment on every new Short within 1h of publish teasing the next name ("X's split is next 👀 Who after?").
- Add every famous Short to playlist "Paycheck Decoded: what famous people really make".
- Reply to name-request comments; make the most-requested names.
## Studio automation (claude-in-chrome; scripts via javascript_tool, no new Function/eval — blocked)
- Upload: navigate .../videos/upload?d=ud, find file-input ref, file_upload, then fill JS (title/desc execCommand insertText,
  [name=VIDEO_MADE_FOR_KIDS_NOT_MFK], #toggle-button, radio 'No', tags chips via Enter), #next-button x3,
  #second-container-expand-button, date trigger -> span.calendar-day, time input value + events, #done-button.
- Visibility edit: /video/ID/edit -> ytcp-video-metadata-visibility edit button -> 'Save or publish' -> radio PRIVATE/ schedule.
## Log
- Dec 20: Clark breakout. Built Reese(21 12:00), Serena(22 12:00), Bueckers(23 12:00), Napier(21 19:00), Skubal(22 19:00). Messi Dec 24 12:00.

## THE GAME (set by Kabir, Dec 20): Level 100 = 15,000 views/day across YouTube + TikTok + Instagram, by Jan 15 2027
Level = floor(100 * log10(1 + daily_views) / log10(1 + 15000)).  (500/day = Lvl 64, 2,000/day = Lvl 79, 5,000/day = Lvl 89, 15,000 = Lvl 100)
Report the level, yesterday's cross-platform views and the gap in every daily message. Start: ~500/day on Dec 20 (Lvl 64).
XP multipliers we control: news-timed famous paychecks, cross-posting every Short to TikTok (@br0kestudentmath) + IG Reels (@brokestudentmath),
pinned teaser comments, weekly long-form (search-led, original analysis).
Cross-posting: same MP4 (<3.8 MB, /home/claude/social), caption says "Follow" not "Subscribe", 5 hashtags, sources line.
TikTok upload: tiktok.com/tiktokstudio/upload, type caption with keyboard (DraftJS breaks with JS insertText), clear filename text first.
IG: Create > Select From Computer > crop menu (bottom-left) > Original > Next > Next > caption > Share.
Long-form: longform/ (data.py, script.py, render_lf.py). Files >3.8 MB can't be uploaded by Claude; send to Kabir.
Income reality: ad revenue on Shorts is small; the NYC-income path is long-form RPM + sponsorships/affiliates once audience exists.

## YouTube checks (from github.com/pedrambuilds/youtube-agent-skill, MIT; clone to /home/claude/ext/yas, run scripts with python3 -I)
- Every upload: titles through skills/yt-title/titlecheck.py check (<= ~60 chars so phones don't cut); descriptions through
  skills/yt-seo/seocheck.py description FILE --words "main phrase" (main phrase in first 150 chars) and seocheck.py tags.
- Never write "#<number>" in a description (it becomes a hashtag above the title); use "No. 25". End with exactly 3 hashtags.
- Long-form: give 3 titles for Studio Test & compare.
- Weekly (Mondays): skills/yt-retention/SKILL.md on the last 7 days of Shorts; log drop-off seconds + fixes here.
- Weekly: skills/yt-ideas/outliers.py on 5-10 competitor channels (money/athlete-pay Shorts) for proven topics.
- Not used (no gain for us): yt-shorts, yt-thumb (our own renderer is better), yt-script/yt-human/yt-hook (our format is set), yt-reply/stats/plan (covered by the daily run).

- Dec 20: long-form lf01 live: https://youtu.be/_iagX-qow0A (public, in playlist, end screen set, A/B title test on). Pinned comment promises NEXT long-form = highest-paid CEOs ranked the same way. Make it.

- Dec 21: Run had no Chrome tools, so no upload, scheduling, pinning or 48h/Studio read. API stats: 28 subs, 2,872 lifetime channel views; daily views lag (last day available Dec 18: 52). Clark 990, Ohtani 196 (Dec 20) = the only recent Shorts >100; none >1,000. No viewer comments on the last 7 days.
- Dec 21: Built bsm92 Whittingham (Michigan ~$24.75M buyout, Congress buyout-cap news Dec 20), fact-checked by a separate agent. MP4 in that session's /home/claude/pending/, NOT scheduled.
- Dec 21: bsm92 is NOT ready to upload: the footer overlaps the counter and the beat 4 text. Footer must be shortened (Skubal's length fits) and re-rendered; that step was blocked by auto mode.

- Dec 21: lf02 CEOs rendered (476s), photo slot for user. Reference formats from user: Forbes top-10 videos (5-6 min, full-screen editorial photos, Ken Burns) and Global Stats bar chart races (no narration, 395K-775K views). Next: pitch bar chart race long-form.

- Dec 21: batch 19 scheduled today: Musk 21s 15:00, Figma/hr 16:30, 200 years 18:00, Ronaldo Xmas 20:30, Cook NYD 22:00 (+ Reese 12:00, Napier 19:00 = 7 today). Compare 48h views vs 2/day days. Studio time field: click, End, Backspace x12, type, Enter (JS value set silently fails -> saved as draft).

- Dec 22: No Chrome tools again: no Studio read, upload, pinning, replies or cross-posts. 2nd run in a row; Kabir must enable Chrome ("Require this computer") or upload by hand.
- Dec 22: Built bsm98 Mariah Carey Christmas song (~$3M in 2022, Billboard via CNBC), fact-checked (fixed "a year" -> "In 2022 alone", "typical big-company worker"). 30.2s, 3.2MB in run's /home/claude/pending/ (sent to Kabir). Upload sheet posts/bsm98_pd_mariah_christmas.md; target Dec 23 19:00 ET.
- Dec 22: Skubal Mets $450M already covered (bsm91). Scouted & skipped: F1 Forbes (Dec 9), Daniel Jones release (Nov 20), creators list (Jun) - too old.

- Dec 23: No Chrome tools a 3rd run in a row: no Studio read, upload, pinning, replies or cross-posts. Stats via Windsor (youtube connector, lags ~3 days): Dec 19 Clark 893 (+1 sub); Dec 20 Ohtani 148, Clark 117, all others <50. Nothing >1,000 since Clark.
- Dec 23: Built bsm99 Kane Parsons (Backrooms) reported $20M A24 deal (Puck, Dec 4) - no fresher big story (Christmas lull). Fact-check fixed: "$400.4M" -> ~$400M, "pays him" -> "reported deal", "$18K a day" -> average, sequel $30M "not final". 29.3s, 3.2MB in /home/claude/pending/. Sheet posts/bsm99_pd_kane_parsons_a24.md; target Dec 24 19:00 ET.
- Dec 23: Scouted & skipped: Taylor Swift $202M Forbes (~Dec 9, keep as backup), Serena (done), Skubal (done), Bichette/Tucker (Jan 2026).

- Dec 23 (chat): rebuilt+uploaded bsm98 Mariah (YT 21:30 Dec 23) and bsm99 Kane (YT Dec 24 19:00); cross-posted both + Serena, Skubal, Bueckers to TikTok + IG. Stats: YT 28d 4.1K, 48h 1,034, 28 subs; Ronaldo Xmas 676 (No.2 ever), Cook 259; Napier/Figma 0 on YT (7-in-a-day split); long-form 4 views. TT ~540 total, IG ~885 total. Level ~72. TikTok: always screenshot after Post and click "Post now" by coordinate, then verify the post list (2 silent failures).
- TODO: Short that points to the long-form (Ronaldo 19h44m clip + "full ranking on the channel").
- Dec 24: No Chrome tools (4th cloud run): no Studio read, upload, pinning, replies or cross-posts. Windsor (lags ~3 days, last day Dec 21): Ronaldo Xmas 658, Cook 260, 200 years 21; nothing >1,000 since Clark.
- Dec 24: Built bsm100 Wembanyama Christmas (Spurs at Knicks 12:00 ET Dec 25): $16.9M salary, ~$206K/game, reported $252M ext., ~$50M less only IF Rose-rule eligible. Fact-check made the $50M conditional + "reported". 32.6s, 3.1MB in /home/claude/pending/. Sheet posts/bsm100_pd_wemby_christmas.md; target Dec 25 10:00 ET.
- Dec 24: Font renders "÷" like "+": write "/" in footers. Scouted & skipped: MrBeast Forbes-style list (Nov 30, done), Curry $203.6M (Oct, done), Makar (Dec 15).


- Dec 25 00:30-01:40 (chat): Kabir flying to India, lands Dec 26 13:00 ET. Scheduled on YT: bsm100 Wemby Dec 25 10:00, bsm101 Ronaldo->long-form funnel Dec 25 19:00, bsm102 Haaland Boxing Day Dec 26 12:00. All 3 already live on TikTok + IG. Slots through Dec 26 12:00 FILLED: daily runs build for Dec 26 19:00 onward. TikTok: wait ~30s on the page after "Post now" before navigating, or the post is lost.
- Dec 25: No Chrome tools (5th cloud run): no Studio read, upload, pinning, replies or cross-posts. Windsor (last day Dec 22): Serena 22, Skubal 16, Cook 10; nothing >100 on Dec 22, nothing >1,000 since Clark.
- Dec 25: Built bsm103 Karl-Anthony Towns (reported 4-yr $220M Knicks ext., Dec 24; $55M avg, $6,279/h, 14.3 h for S&P 500 median $89,744, $50M+ under max). Fact-check fixed "typical worker" -> S&P 500 worker, spoken rounding, deal credit. 32.6s, 3.3MB in /home/claude/pending/. Sheet posts/bsm103_pd_towns_220m.md; target Dec 26 19:00 ET.
- Dec 25: Voice Action failed once on a 503 during setup; re-running the failed job fixed it. Footer up to ~226 chars fits (3 lines).
- Dec 26: No Chrome tools (6th cloud run): no Studio read, upload, pinning, replies or cross-posts. Windsor (last day Dec 23): Bueckers 77, Serena 27, Skubal 22; nothing >100 since Dec 21 (Ronaldo 655, Cook 248), nothing >1,000 since Clark.
- Dec 26: Re-rendered bsm103 Towns (pending dir was wiped; audio was already tightened, so skip tighten.py). Built bsm104 Robert Downey Jr. reported $100M+ Doom deal (2 films, ~$50M each, 1,114 yrs at $89,744) + Doomsday $365.3M US+Canada opening (Dec 18-20). Fact-check fixed "US" -> US & Canada and the credit (The Numbers/AP). 34.3s, 3.5MB. Sheet posts/bsm104_pd_downey_doom.md; target Dec 27 12:00 ET.
- Dec 26: Encode used: 2-pass libx264 700k veryfast + aac 96k, faststart (enc.sh pattern). Scouted & skipped: Kim Joo-won KBO (not US-known), Towns (done).

- Dec 26 (chat, Kabir in India, browser in IST): bsm103 Towns scheduled YT 27 Dec 05:30 IST = Dec 26 19:00 ET; posted IG. TikTok is BLOCKED in India (error page) -> no TikTok posts while Kabir is there. Studio schedule picker uses browser time zone (now GMT+0530): convert ET slots (12:00 ET = 22:30 IST, 19:00 ET = 05:30 IST next day). YT 48h views 253 (holiday dip); Wemby 45-52, Ronaldo funnel 27, Messi 78. IG ~60-137 per reel.
- Dec 26 (chat): bsm104 Downey scheduled YT 27 Dec 22:30 IST = Dec 27 12:00 ET; posted IG. TikTok pending for 103/104 (India block).

- Dec 27: No Chrome tools (7th cloud run): no Studio read, upload, pinning, replies or cross-posts. Windsor (last day Dec 24): Messi 57, Bueckers 26, Kane 8, Mariah 6; nothing >100 since Dec 21 (Ronaldo 658, Cook 260), nothing >1,000 since Clark.
- Dec 27: Christmas news lull (no big pay story <72h). Built bsm105 Jeremiah Smith (Heisman, On3 NIL $5M; OSU backers exploring a package, Dec 19) vs 2026 No. 2 pick Bailey 4y $54.6M (~$13.65M/yr, 2.7x). Fact-check fixed "building"->"exploring", "this year's"->2026, "almost 3x"->2.7x. 29.1s, 3.0MB in /home/claude/pending/. Sheet posts/bsm105_pd_jeremiah_smith.md; target Dec 27 20:00 ET (06:30 IST Dec 28).
- Dec 27: Scouted & skipped: Taylor Swift $202M (Forbes 2025 list, recirculated), Rogan $82M (Jul), Chalamet Dune 3 $15M (unsourced), Neymar Santos ext. (no salary), NFL Christmas incentives (no big names). Forbes 2026 musicians list likely ~Dec 30-Jan: watch for it.
- Dec 27 (chat): bsm105 Jeremiah Smith scheduled YT 28 Dec 06:30 IST = Dec 27 20:00 ET; posted IG; added to TikTok backlog. Next empty slot: Dec 28 12:00 ET (22:30 IST).
- Dec 28: No Chrome tools (8th cloud run): no Studio read, upload, pinning, replies or cross-posts. Windsor (last day Dec 25): Wembanyama 32, Kane 27, Messi 22; nothing >100 since Dec 21 (Ronaldo 658, Cook 260), nothing >1,000 since Clark.
- Dec 28: Lull again. Built bsm106 Arch Manning NIL valuation -$4.3M ($6.8M entering 2025 -> $2.5M for 2026, On3 Jul) vs Smith $5M, Rose Bowl vs Wake Forest Jan 1. Fact-check fixed "lost" -> valuation dropped, Dec-vs-Jul comparison, Smith source date. 31.2s, 3.2MB in /home/claude/pending/. Sheet posts/bsm106_pd_arch_manning.md; target Dec 28 12:00 ET (else 20:00 ET).
- Dec 28: Scouted & skipped (all >72h or done): Mason Miller $83M (Dec 1), Arraez $45M (Nov 29), Sayin OSU return (Dec 13), Gauff Sportico $41.8M (Dec 4), Shedeur $17.7M royalties (May), Swift Arrowhead cash (no figures). Repo moved: remote is kabirr06/BROKE-STUDENT-MATH.
- Dec 29: No Chrome tools (9th cloud run): no Studio read, upload, pinning, replies or cross-posts. Windsor (last day Dec 26): Wembanyama 44, Haaland 35, Towns 34; nothing >100 since Dec 21, nothing >1,000 since Clark.
- Dec 29: Re-rendered bsm106 Arch (pending wiped; NOT yet uploaded). Built bsm107 Kirby Smart ~$36,438/day ($13.3M On3 2026 No. 1 / 365), 2.5 days = $89,744 median, 2024 deal 10y $130M, Peach Bowl vs BYU Jan 1 4pm ET. Fact-check fixed "top salary" -> No. 1 on On3's list (spring lists had Cignetti first), Peach source. 30.8s, 3.2MB in /home/claude/pending/. Sheet posts/bsm107_pd_kirby_smart.md; target Dec 30 12:00 ET.
- Dec 29: Scouted & skipped: Dickert Michigan $64M (Dec 11), Jumanji Christmas Day record (no Johnson pay source), Pugh box-office weekend (no pay), Forbes 2026 musicians list not out yet.
- Dec 29 (chat): bsm106 Arch scheduled YT 29 Dec 22:30 IST (12:00 ET), bsm107 Kirby 30 Dec 06:30 IST (20:00 ET Dec 29). IG NOT posted: Chrome IG logged in as Kabir personal (kabirdhanak06) -> NEVER post unless profile = brokestudentmath; check before Create. Dec 28 slots missed (no Chrome in cloud run).
- Dec 30: No Chrome tools (10th cloud run): no Studio read, upload, pinning, replies or cross-posts. Windsor (last day Dec 27): Jeremiah Smith 53, Towns 39, Downey 36; nothing >100 since Dec 21, nothing >1,000 since Clark.
- Dec 30: Built bsm108 DeMar DeRozan gave up $2,272,448 (rest of $3,876,529 vet-min) to get out of Nuggets deal (waived Dec 28; Fischer via Hoops Rumors Dec 29) = 25.3 yrs of $89,744. Fact-check fixed "gave back/leave his job" -> "gave up/get out of his contract", 72/174 incl. waiver days, "if unclaimed". 31.4s, 3.2MB in /home/claude/pending/. Sheet posts/bsm108_pd_derozan_gave_back.md; target Dec 30 20:00 ET. HOLD if a team claims him off waivers.
- Dec 30: Scouted & skipped: Trae Young $212M (Jun), Swift $202M (Forbes Dec 7), Huang $1 pay (Dec 9, sensitive), CFP coach bonuses (Dec 8), Simeone offer (rumour, not US-known). Forbes musicians list still not out (2025's came Dec 31).
- Dec 30 (chat): bsm108 DeRozan scheduled YT 30 Dec 22:30 IST (12:00 ET). IG still on Kabir personal -> not posted (106,107,108 waiting). YT 48h views 75 (lowest yet); Arch 0 views, Kirby 34, Towns 97, J.Smith 74, Downey 65.
- Dec 30 (chat): IG switched to brokestudentmath; posted 106 Arch, 107 Kirby, 108 DeRozan to IG.
- Dec 31: No Chrome tools (11th cloud run): no Studio read, upload, pinning, replies or cross-posts. Windsor (last day Dec 28): Towns 25, Downey 23, J.Smith 19; nothing >100 since Dec 21, nothing >1,000 since Clark.
- Dec 31: Built bsm109 MrBeast Squid Game 1B views: $3,700,115.55 YouTube revenue (his Dec 26 X post, Tubefilter Dec 28) = ~$3.70/1K views vs ~$3.5M cost ($2M build + $1.5M prizes incl. $456K) = ~$200K before sponsor money. Fact-check fixed "ads paid him", $456K inside prizes, profit wording. 32.9s, 3.4MB in /home/claude/pending/. Sheet posts/bsm109_pd_mrbeast_squid_game.md; target Dec 31 12:00 ET (else 20:00).
- Dec 31: Forbes 2026 musicians list still not out at run time. tighten.py took 48.2s -> 35.7s (long beat 3); keep voice lines shorter.
- Jan 1: No Chrome tools (12th cloud run): no Studio read, upload, pinning, replies or cross-posts. Windsor (last day Dec 29): channel 41 views (Dec 27 150, Dec 28 68), 0 subs gained Dec 25-29; Kirby 30, Towns 25, Downey 23; nothing >100 since Dec 21, nothing >1,000 since Clark.
- Jan 1: Forbes 2026 musicians list OUT today (Matt Craig, Dec 1 2025-Dec 1 2026). Built bsm110 Bruno Mars No. 1 $345M: 77 stadium shows since April = ~$4.5M/show even split, ~$945K/day, 3,844 yrs of $89,744; Swift No. 18 $72M. Fact-check fixed Forbes credit, "since April", even-split wording, typical->median. 32.3s, 3.3MB in /home/claude/pending/. Sheet posts/bsm110_pd_bruno_mars_345m.md; target Jan 1 20:00 ET. Backups from list: Weeknd $330M, RHCP $270M, Styles $220M, Bad Bunny $215M.
- Jan 2 (chat): bsm109 Togi GoPro published YT now (0wVKneuQyN4) + IG. bsm110 Bruno Mars YT 2 Jan 22:30 IST (12:00 ET), bsm109 MrBeast 3 Jan 06:30 IST (20:00 ET Jan 2); both on IG. New daily task trig_011TYtP2LZW2LQxqvyLGsdfs (2/day, stars first, cross-post, full report); old trig_01CmULoTxeHHLzryFbwdR3Dr still enabled (auto mode blocked disabling) -> Kabir to turn off. Real-person photos: still not used (Claude rule).
- Jan 2: No Chrome tools (13th cloud run): no Studio read, upload, pinning, replies or cross-posts. Windsor (last day Dec 30): channel 112 views (Dec 29: 41), 7d Dec 24-30 731, 26d 5,052; 0 subs gained Dec 20-30; nothing >1,000/day since Dec 21.
- Jan 2: Built from Forbes 2026 musicians list (Jan 1): bsm111 The Weeknd No. 2 $330M (65 shows, ~$5.1M/show even split, $500M tickets, 3,677 yrs, $15M behind Bruno) and bsm112 Harry Styles No. 4 $220M from 3 venues (12 Wembley + 10 Amsterdam + 30 MSG = 52, ~$4.2M/show, 2,451 yrs). Fact-check: all numbers pass; fixed "staying put instead of touring" reason, "3 VENUES" not cities, even-split labels. 30.9s/30.8s, 3.2MB each in /home/claude/pending/. Sheets posts/bsm111*, bsm112*; targets Jan 3 12:00 ET (22:30 IST) and Jan 3 20:00 ET (06:30 IST Jan 4).
- Jan 2: Footer >226 chars was shortened to 224 (dropped author). Next from list: Bad Bunny $215M (tour grossed $400M+ with no US show), RHCP $270M (WMG bought masters ~$300M).
