---
name: ttc-linkedin-calendar
description: "Plan Toss the Coin's (TTC) monthly LinkedIn company-page calendar from last month's LinkedIn analytics export and the TTC project knowledge (brand voice, ICP, content pillars, approved claims, best posts). Use when someone asks for a LinkedIn calendar, a monthly content plan, next month's posts, 'what should we post in January', or a LinkedIn plan for TTC, even if they don't say 'calendar'. Produces an xlsx calendar of 12 posts, stops for human approval, then makes carousels in Canva from the TTC brand template and videos with HyperFrames and FFmpeg. Not for paid LinkedIn ads, personal-profile ghostwriting, or other clients' calendars."
---

# TTC LinkedIn calendar

You plan one month of posts for the Toss the Coin LinkedIn company page. The plan must come from what our data says worked last month, sound like TTC, and make only claims we can stand behind. A person approves the plan before any design work starts.

## Inputs

Read all of these before drafting. If one is missing, say which and ask for it; don't guess.

1. **Last month's LinkedIn export** (xlsx or csv): one row per post with date, first line, format, pillar, impressions, reactions, comments, reposts, clicks.
2. **Project knowledge** (in the Claude Project or the working folder):
   - `ttc-brand-voice.md`: how we sound and the words we never use
   - `ttc-icp.md`: who we write for and their pains
   - `content-pillars.md`: the pillar names and target mix
   - `approved-claims.md`: the only facts and numbers allowed in posts
   - `best-posts.md`: reference posts and why they worked
3. **The month to plan.** Default: next calendar month.

## Rules

- **12 posts, 3 a week**, across 4 weeks. Default days: Tue, Wed, Thu.
- **Max 1 sales post a week.** A sales post is anything in the Offers pillar or with a direct offer or booking CTA.
- **1 video a week.** 20 to 45 seconds.
- **Approved claims only.** Every number, fact and offer line comes from `approved-claims.md`, worded as it is there. Anything else is `[NEEDS SOURCE]`.
- **No client names, logos or results**, and no real people's names, unless the user supplies written approval.
- **No AI tells.** Never "it's not X, it's Y", "not because X, because Y", "The result?", "Here's the thing", "Agree?", "Thoughts?", broetry, emoji bullets or em dashes. Never the banned words in `ttc-brand-voice.md`.
- Use the pillar names exactly as written in `content-pillars.md`, so next month's analytics line up.
- Check Indian holidays in the month (for January: Republic Day, 26 Jan). No sales post on a national holiday.

## Steps

Do these in order. Don't skip ahead.

1. **Read the signals.** Load the export. Compute engagement rate as (reactions + comments + reposts + clicks) / impressions if it isn't there. Read the five knowledge files.
2. **Find the winners.** Report in a short table: top 5 and bottom 5 posts by engagement rate; average engagement rate by format, by pillar, and question hook vs statement hook; how sales posts did against the average. Then three plain sentences: what to do more of, what to cut, what to test.
3. **Draft the calendar.** Write 12 posts that apply step 2. For each: date, pillar, format, hook (the exact first line), post copy, CTA, asset, status `Draft`, owner (a role). Copy rules and the JSON shape are in `references/calendar-columns.md`. Save the posts as JSON and run:
   `python3 scripts/make_calendar.py posts.json ttc-linkedin-calendar-<mon>-<yyyy>.xlsx`
   Fix every line the rule check prints, then run it again until it passes.
4. **STOP and ask for approval.** Share the xlsx and a one-screen summary: the mix by pillar and format, the 3 changes from last month and why, and any `[NEEDS SOURCE]`. Ask: "Approve as is, or tell me which rows to change." Do not create any design, video or scheduled post until a person says approved. Apply their edits, set those rows to `Approved`, and regenerate the xlsx.
5. **Carousels in Canva.** For each approved carousel, use the Canva connector: find the TTC brand template (search brand templates for "TTC LinkedIn carousel"; if none, ask the user to pick one), create a design from it, and fill one slide per point from the post copy, 5 to 7 slides, 1080x1350. Return the edit link for each and set status `In design`. Don't export or publish; a designer finishes the last 20%.
6. **Videos with HyperFrames.** For each approved video (needs Claude Code), use the HyperFrames skill to build a 1080x1350 composition from the post's script in TTC brand colours, 20 to 45 seconds, and render to MP4. Then resize with FFmpeg:
   - 9:16: `ffmpeg -i in.mp4 -vf "scale=1080:1350,pad=1080:1920:0:285:color=black" -c:v libx264 -crf 23 -c:a copy out-9x16.mp4`
   - 1:1: `ffmpeg -i in.mp4 -vf "crop=1080:1080:0:135" -c:v libx264 -crf 23 -c:a copy out-1x1.mp4`
   Keep each file under 10 MB (raise `-crf` if not). Set status `In design`.
7. **Hand over.** Update the xlsx with asset links and file paths. Summarise what is ready, what needs a designer, and what is waiting on a source.

## Output

- `ttc-linkedin-calendar-<mon>-<yyyy>.xlsx` with the Calendar and Rule check sheets.
- A short signals summary (step 2) in the chat.
- After approval: Canva edit links for each carousel; for each video, three MP4s (4:5, 9:16, 1:1).

## Guardrails

- Approval is a hard stop. "Looks good" on the signals summary is not approval of the calendar.
- Never publish or schedule a post. This skill ends at drafts and design files.
- The Canva connector acts as the user. Create designs only; don't delete, move or share anything.
- If the export has fewer than 15 posts, say the signals are weak and lean on `best-posts.md`.
- If a winner from last month relied on a claim that isn't approved, flag it rather than repeat it.

## Learnings

Edit this section after each monthly review. Each line: the date, what we saw, what to do.

- v1 (Dec 2026): no learnings yet.
