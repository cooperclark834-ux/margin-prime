# Research Access Assessment (2026-12-13)

Nothing about social platforms was researched in this pass. This is what's reachable today and what each path needs.

| Source | Access now | What's needed | What it can give |
|---|---|---|---|
| YouTube Shorts | ❌ no API key | Google Cloud project + YouTube Data API v3 key (free, 10,000 units/day; a search costs 100) | search by query/date, view/like/comment counts, channel subscriber counts, so outlier ratio (views ÷ subs) is computable. No retention data for other creators. Video files are not downloadable under the ToS; analysis = metadata + public page + thumbnails. |
| Instagram Reels | ❌ | Meta developer app + Instagram Business/Creator account; Graph API `business_discovery` and hashtag search (30 unique hashtags / 7 days) | metrics for public Business/Creator accounts and their media; no general Reels search. Scraping is against Meta's terms, so I won't build it. |
| Reference import (fallback, per directive) | ✅ works now | Coop pastes links or uploads clips he's allowed to use | full frame/audio analysis through the same `mp.analyze` pipeline |
| Web search | ✅ in Claude sessions | none | articles/trend pieces; not platform metrics |
| Own analytics | ❌ | YouTube Analytics API (OAuth) / Instagram Insights (Graph API) | real retention, completion, shares for Coop's own posts (highest evidence tier) |

Recommendation: start with YouTube (cheapest, best metadata), run the reference-import workflow for Instagram, and add own-account analytics as soon as the first video is published.
