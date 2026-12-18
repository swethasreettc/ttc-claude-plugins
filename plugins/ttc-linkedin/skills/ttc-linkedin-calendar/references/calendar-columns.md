# Calendar columns

One row per post. `scripts/make_calendar.py` writes them in this order.

| Column | JSON key | What goes in it | Example |
|---|---|---|---|
| Week | `week` | 1 to 4 within the month. Filled from the date if left out. | 2 |
| Date | `date` | `YYYY-MM-DD`. Tue, Wed, Thu by default. | 2027-01-12 |
| Day | `day` | Filled from the date if left out. | Tue |
| Pillar | `pillar` | Exact name from `content-pillars.md`. | B2B buyer & positioning |
| Format | `format` | Text, Carousel, Video, Image or Poll. | Carousel |
| Hook | `hook` | The first line, exactly as it will appear. | Is your positioning something only you could say? |
| Post copy | `copy` | Full post body, 80 to 220 words, no em dashes. For a carousel, the caption plus `Slides: 1) ... 2) ...`. For a video, the caption plus `Script:` with timings. | |
| CTA | `cta` | One action. Links go in the first comment. | Save this for your next positioning review |
| Asset | `asset` | What design or video needs to exist, and its size. | Canva carousel, 5 slides, 1080x1350, brand template |
| Status | `status` | Draft, Approved, In design, Scheduled, Published, Dropped. Starts as Draft. | Draft |
| Owner | `owner` | A role, not a person's name, until the team assigns it. | Content lead |

Optional keys: `sales: true` marks a sales post when the pillar is not Offers. `source` records which approved claim a number came from.

## JSON example

```json
{
  "month": "January 2027",
  "posts": [
    {
      "date": "2027-01-05",
      "pillar": "AI-native marketing",
      "format": "Carousel",
      "hook": "How much of your 2027 plan did AI write, and who checked it?",
      "copy": "Caption... Slides: 1) ... 2) ... 3) ... 4) ... 5) ...",
      "cta": "Save it for your planning review",
      "asset": "Canva carousel, 5 slides, 1080x1350, TTC brand template",
      "owner": "Content lead"
    }
  ]
}
```

## Running it

```bash
python3 scripts/make_calendar.py posts.json ttc-linkedin-calendar-<mon>-<yyyy>.xlsx
```

The script prints a rule check (12 posts, 3 a week, max 1 sales post a week, 1 video a week, no em dashes) and writes it to a "Rule check" sheet. Fix every line before asking for approval.
