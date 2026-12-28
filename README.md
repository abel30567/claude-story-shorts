# claude-story-shorts

**The reel's method, reproduced — and fixed.** A complete operating system for
running an AI story-Shorts channel with Claude + Everygen, centered on
[`CLAUDE.md`](CLAUDE.md): a spec a Claude agent can execute end-to-end, with the
originality, QC, and economics guardrails the reel leaves out.

> Source reel: [@mikeylikesdough](https://www.instagram.com/reel/DhdaYwcPRgs/)
> (Michael Schneider), posted 2026-12-27. Full detail log in
> [`research.md`](research.md). Credit to him for the format spark; everything
> here is an independent build, and the verdict below is ours.

## What the reel claims

- **"$61,866/month"** from YouTube Shorts "story videos", shown as a hook overlay
  and asserted in speech ("last month I made about $62,000").
- Everything automated with Claude: the AI "pulls real-life footage from the
  internet", assembles Shorts with voiceover and captions; he only posts.
- Workflow: go to everygen.ai → click MCP → connect to Claude → "type one
  sentence" (his demo prompt, partially legible: *"Using Everygen, give me a
  story about helping an old man"*).
- "Upload a few of these every day and come back and thank me later."
- CTA: comment "Claude" for a free step-by-step guide. The only sponsorship
  disclosure is a `#everygenpartner` hashtag; no paid-partnership label.

## Verdict (researched 2026-12-27; sources in research.md)

**The method is real. The income claim is unverified and extraordinary. The
cadence doesn't fit the tool's own pricing. The format as shown sits in
YouTube's highest demonetization-risk category.**

| Claim | Check | Result |
|---|---|---|
| Everygen + Claude MCP exists | everygen.ai: hosted MCP at `https://everygen.ai/api/mcp`, OAuth 2.1, on every paid plan | ✅ Verified |
| $61,866/month from Shorts | At measured RPM $0.07–$0.20/1k engaged views (US median $0.328), that needs **~189M–884M engaged views/month** | ⚠️ Unverified; no analytics shown |
| The "111M" view video | Badge overlaid on a clip, not an analytics screen; at top US RPM ≈ **$36k total**, not per month | ⚠️ Unverified |
| Bank screen proves income | Balance ~$65,0xx (digits obscured), one "GOOGLE LLC ADY…" credit ending "…6.00", no date | ⚠️ Proves a payment exists, not the amount/period |
| "A few every day" via Everygen | ~60–90 videos/mo ≈ 4,200–8,800 credits/mo; top listed plan is 1,000 credits/mo | ❌ Doesn't fit listed plans |
| Scraped footage + template stories monetize | YouTube "inauthentic content" + reused-content policies target exactly this | ❌ Highest-risk format |

## The math (show your work)

RPM = revenue per 1,000 **engaged** views (public view counts overstate these).
AIR Media-Tech measured 274 channels (2026-09-16): most niches $0.07–$0.20;
US median $0.328, UK $0.166, India $0.008; entertainment $0.07–$0.12.
Creators keep 45% of their allocated Creator Pool share.

| Monthly target | @ $0.328 (US) | @ $0.20 | @ $0.07 |
|---|---:|---:|---:|
| $1,000 | ~3.0M views | 5.0M | ~14.3M |
| $10,000 | ~30.5M | 50M | ~142.9M |
| **$61,866 (claim)** | **~188.6M** | **~309.3M** | **~883.8M** |

Credit math (estimate, 480p Seedance-class ~7 credits per ~4s clip): a 40–55s
story Short needs ~10–14 clips ≈ **70–98 credits/video** before retakes.
Starter (200 cr) ≈ 2–3 videos/mo; Pro (500) ≈ 5–6; Creator (1,000) ≈ 10–14.
Reproduce/adjust with [`tools/economics.py`](tools/economics.py).

And from **2027-02-01**, the Creator Pool pays only channels with ≥10M qualified
Shorts views in the prior 90 days, every month. Volume spam gets *less*
viable, not more.

## What this repo does better

| Reel's version | This repo |
|---|---|
| "Pulls real-life footage from the internet" | **Original invented stories only** — reused-content policy is a hard rule |
| One sentence → generic template video | Recurring original characters + 6 rotating formats (YouTube explicitly allows AI visualizing a story you invented) |
| Same "THIS MAN…" template every time | Hook-pattern rotation; never same format 3× in a row |
| No QC, no disclosure shown | QC gate vs inauthentic/reused policy; altered-content label always YES |
| Fake-true-story framing implied | Fiction presented as fiction; factual-claim ban |
| "A few every day" (unfunded by credits) | Cadence derived from credit budget; break-even views per video |
| No analytics | Retention/swipe-away thresholds, kill/scale rules, weekly review ritual |
| Income hype | RPM-band math, stop-loss criteria, no income promises anywhere |

## Quickstart

1. Read [`research.md`](research.md) so you know what you're actually signing up for.
2. Point your Claude agent at [`CLAUDE.md`](CLAUDE.md) — in Claude Code, drop it
   in your project root; in claude.ai, attach/paste it and connect the Everygen
   MCP connector (`https://everygen.ai/api/mcp`, Settings → Connectors → Add
   custom connector). The spec walks the agent through setup, the first 14 days,
   and the weekly loop.
3. Sanity-check any package before publishing:
   `python3 tools/validate_package.py examples/01-the-cane-at-the-crossing`
4. Run the numbers before upgrading a plan: `python3 tools/economics.py --help`

## What's inside

- **`CLAUDE.md`** — the operating spec: setup, credit budgeting, story engine,
  script/generation/QC/upload specs, analytics loop, economics, hard rules,
  copy-paste prompt templates, first-14-days launch plan.
- **`research.md`** — frame-by-frame reel log, Everygen facts, RPM/policy facts
  with sources and dates, claim-by-claim verification table.
- **`examples/`** — two complete story packages (script, scene prompts, captions,
  upload metadata) proving the spec produces concrete output.
- **`tools/economics.py`** — stdlib calculator: earnings scenarios, views needed
  for a target, videos per plan, break-even.
- **`tools/validate_package.py`** — checks a story package against the spec.
- **`templates/`** — upload metadata, analytics tracker CSV, weekly review.
- **`tests/`** — stdlib unittests for both tools.

## Honest notes

- **Not verified:** Michael Schneider's income, his channel identity/analytics,
  the contents of his "free guide", Everygen Wizard/template credit pricing
  (per-clip math here is a labeled estimate from listed Seedance rates), and
  whether his demo video was generated exactly as shown.
- Facts are dated **2026-12-27**. Prices, RPMs, and YouTube policy move;
  `CLAUDE.md` §3 requires monthly re-checks.
- This repo makes **no income promise**. Most channels earn $0 for a long time;
  YPP requires 1,000 subs + 10M qualified Shorts views/90 days before ad money
  exists at all. The edge here is originality + retention discipline, not a
  money printer.
- Everygen warning: use **everygen.ai** only — `everygen-ai.com` is an
  unaffiliated lookalike (checked 2026-12-27).

## License

MIT. The reel and its frames belong to their creator; this repo contains no
copied footage, scripts, or guide content — only factual summary, analysis,
and original material.
