# Research — @mikeylikesdough "story videos" reel

All reel details extracted frame-by-frame from the video itself. External facts
researched **2026-12-27**; each carries its source and date. Anything not
verified is labeled as such. This file is the evidence base for `README.md`'s
verdict and `CLAUDE.md`'s guardrails.

## 1. The reel

- **URL:** https://www.instagram.com/reel/DhdaYwcPRgs/
- **Creator:** @mikeylikesdough (Michael Schneider, verified account)
- **Posted:** 2026-12-27 · **Duration:** ~82s · ~1.3K likes, ~865 comments at
  extraction (many comments are just "Claude", i.e. CTA responses)
- **Caption:** "it's really that simple 🤷🫣 #claudeai #aitools #aitutorial
  #sidehustles #everygenpartner"
- **Disclosure:** NO paid-partnership label on the post. The only disclosure is
  the `#everygenpartner` hashtag. (Whether that satisfies disclosure rules is a
  judgment call for platforms/regulators; factually, there is no label.)
- **Bio:** "Showing you how to get that 🍞🤑 Follow to learn how 💪 @everygen.ai"

### 1.1 Sequence log

1. **Hook.** Overlay text "$61,866/month". Speech: "I cracked the code. I'm in
   my 40s. I have a job just like everybody else. And last month I made about
   $62,000 with YouTube Shorts."
2. **Bank phone screen.** Balance appears to be ~$65,0xx with middle digits
   obscured — notably **not** $61,866. A "GOOGLE LLC ADY…" transaction and an
   "…ACH CREDIT" amount ending "…6.00" with leading digits cut off. No readable
   date. The $61,866 figure exists only in speech/overlay; the screen does not
   corroborate the amount, the period, or that it came from Shorts alone.
3. **Framing.** "Obligatory like and save… anyone with a phone and access to
   internet could do this… I'm not selling anything… 95% of people will do
   absolutely nothing… I believe in good karma. I'm not a gatekeeper."
4. **Method.** "Story videos" on YouTube Shorts. Example inset clip: a boy in a
   baseball cap, burned-in caption "THIS 12-YEAR-OLD", and a view-count badge
   "111M" **overlaid on the clip** — not an analytics screen. No channel name,
   subscriber count, revenue figure, or YouTube Studio dashboard appears
   anywhere in the reel.
5. **Automation claim.** "Everything's automated with Claude. The AI tool…
   basically pulls real-life footage from the internet and then puts it
   together in YouTube Shorts format and it does this with voiceover and
   captions. Only part that I'm actually doing is posting."
   ⚠️ "Pulls real-life footage from the internet" is, taken literally, a
   description of reused content (see §4).
6. **Demo (~10s, filmed off a laptop).** everygen.ai sidebar visible: Home,
   Wizard — Creator Agent, AI Editing, Video Generator, Image Generator,
   Tools, MCP. Speech: "Go to everygen.ai, click MCP, connect it to Claude,
   then type one sentence." The MCP connection itself is **not shown**.
   Claude screen: Free plan, model shown as "Sonnet 5.5 / Medium", prompt
   partially legible: "Using Everygen, [gi]ve me a story about helping an
   o[ld man]". Generated result shown ~2s on a phone: older man with a cane in
   a parking lot by a white pickup truck, burned-in caption "THIS MAN WITH A
   CANE". No settings, voice choice, duration, or credit cost shown.
7. **Upload.** YouTube Studio drag-and-drop dialog only. Filename partially
   readable: `gemini_generated_video_8e8ba879.mp4`. Speech: "Upload a few of
   these every day and come back and thank me later." No title, description,
   tags, altered-content disclosure, or scheduling shown.
8. **CTA.** Comment "Claude" for a free step-by-step guide. No price or link
   shown in the reel.

### 1.2 What the reel does not show (material omissions)

- Any YouTube analytics: channel, views over time, RPM, revenue by video.
- That the bank credit is one month, Shorts-only, or net of tool costs.
- The MCP connection working, generation settings, credit consumption, or how
  many attempts a usable video takes.
- Title/description/disclosure practices at upload.
- Any mention of YPP thresholds, inauthentic/reused-content policy, or the
  Feb 2027 Creator Pool rule (§4).

## 2. Everygen facts (checked 2026-12-27)

Sources: everygen.ai/llms.txt, everygen.ai/faq, and an
artificialintelligencetoolslist.com review (published 2026-10-27, checked
2026-12-21).

- Everygen (everygen.ai; formerly Viewmax; Viewmax LLC) is an AI video/image app
  bundling multiple models: Seedance, Kling, Gemini Omni, MiniMax, Grok
  Imagine, Wan, Nano Banana, GPT Image. Includes a "Wizard" creator agent,
  voiceover, and captions.
- **Hosted MCP server:** `https://everygen.ai/api/mcp`, OAuth 2.1, usable from
  Claude/Cursor/ChatGPT on **every paid plan**; tool calls spend plan credits.
  This part of the reel's workflow is real.
- **No free plan.** Pricing at check time:
  - Starter: $24/mo, or $9/mo billed annually — 200 credits/mo
    (≈28 Seedance 2.5 clips of 4s at 480p, i.e. ~7 credits/clip).
  - Pro: $49/mo, or $19/mo billed annually — 500 credits/mo.
  - Creator: $139/mo, or $49/mo billed annually — 1,000 credits/mo.
- Credits **do not roll over**. The Oct 2026 review notes no refunds and an
  auto-refill feature that keeps charging until turned off.
- ⚠️ **everygen-ai.com is a different, unaffiliated lookalike.** Use
  everygen.ai only.
- **Not verified:** Wizard/template-mode credit pricing (may differ from raw
  per-clip rates), exact per-model/per-resolution credit tables beyond the
  Seedance 480p anchor above, generation quality/consistency in practice.

## 3. YouTube Shorts economics (checked 2026-12-27)

- Creators keep **45%** of their allocated Creator Pool share; the pool is
  split by **engaged views** per country. Public view counts overstate engaged
  views, so revenue math on public counts is optimistic.
- **RPM** (revenue per 1,000 engaged views), AIR Media-Tech measurement of 274
  channels, 2026-09-16: most niches **$0.07–$0.20**; US median **$0.328**,
  UK $0.166, India $0.008; entertainment niche **$0.07–$0.12**.
  → 1M engaged views ≈ $70–$200 (≈$330 if the audience is US-heavy).
- **YPP ad tier:** 1,000 subscribers + 10M qualified Shorts views in 90 days
  (or 4,000 watch hours / 12 months). Before that: $0 ad revenue.
- **From 2027-02-01:** the Creator Pool pays only channels with ≥10M qualified
  Shorts views in the prior 90 days, every month. New applicants need
  20M/90 days or 8,000 watch hours.

### 3.1 Derived math (arithmetic, reproducible via tools/economics.py)

Views needed for $61,866/month = 61,866 ÷ RPM × 1,000:

| RPM | Engaged views/month needed |
|---:|---:|
| $0.328 (US median) | ~188.6M |
| $0.20 (top of typical band) | ~309.3M |
| $0.07 (bottom of typical band) | ~883.8M |

- The reel's shown "111M" video at the top US rate: 111,000 × $0.328 ≈
  **$36,408 total over the video's life**, not per month — and only if every
  public view were an engaged, US, monetized view, which overstates it.
- Credit math (estimate): 40–55s story at ~4s/clip = 10–14 clips; at
  ~7 credits/clip (480p) = **70–98 credits/video** before retakes; 720p/1080p
  cost more; Wizard/template pricing may differ.
  - Starter 200 cr ≈ 2–3 videos/mo · Pro 500 ≈ 5–6 · Creator 1,000 ≈ 10–14.
  - "A few every day" (~60–90/mo) ≈ **4,200–8,800 credits/mo** — 4–9× the top
    listed plan. Auto-refill would be doing heavy, paid lifting.
- Break-even example: Creator annual $49/mo ÷ 11 videos ≈ $4.45/video →
  ~22,300 engaged views/video at $0.20 RPM (~63,600 at $0.07) just to cover
  the tool subscription.

## 4. YouTube policy facts (checked 2026-12-27)

- **"Inauthentic content"** policy (renamed 2025-07-15; regrouped Jul 2026 into
  generic/repetitive, unsatisfying/off-putting, and AI personas on sensitive
  topics): mass-produced, generic, repetitive, or template AI content is
  **ineligible for monetization**. YouTube's not-allowed examples include
  "many narrated stories with only small differences between them" and
  generic-template AI content. Allowed: AI used to visualize an **original
  character/story you invented**.
- **Reused content** (others' footage without meaningful transformation) is
  separately ineligible — directly relevant to "pulls real-life footage from
  the internet".
- Review is **channel-level**: a templated back catalog can demonetize the
  whole channel, not just individual videos.
- Realistic AI content requires the **altered-content label**; the label alone
  does not cut reach or earnings.
- Monetization rejection: appeal within **21 days**; reapply after **30 days**
  (90 days after a later rejection).

## 5. Claim-by-claim verification

| # | Claim (reel) | Status | Basis |
|---|---|---|---|
| 1 | Made ~$61,866 last month from Shorts | **Unverified** | Speech/overlay only; bank screen obscured, undated, amount ≠ claim; needs ~189M–884M engaged views/mo at measured RPM |
| 2 | A story video got 111M views | **Unverified** | Badge overlaid on clip; no analytics, channel, or date |
| 3 | Everygen exists; MCP connects to Claude | **Verified** | everygen.ai docs/FAQ, checked 2026-12-27 |
| 4 | One sentence generates a story Short | **Plausible, partially shown** | ~2s of result shown; settings/cost/retakes not shown |
| 5 | Tool "pulls real-life footage from the internet" | **As stated, policy-toxic** | Reused-content ineligibility (§4); also unverified as a product description |
| 6 | "Upload a few every day" is sustainable on the tool | **Contradicted by listed pricing** | Needs ~4,200–8,800 cr/mo vs 1,000 cr top plan (estimate) |
| 7 | Anyone with a phone + internet could do this | **Misleading** | Needs paid plan (no free tier), YPP thresholds, policy compliance; most channels earn $0 |
| 8 | "I'm not selling anything" / free guide | **Unverified** | Guide contents not examined; #everygenpartner indicates a commercial relationship with Everygen |
| 9 | Format monetizes as shown | **Contradicted as a general claim** | Template narrated stories + reused footage are named ineligibility examples; Feb 2027 pool threshold adds a second wall |

## 6. Explicitly not verified

- Michael Schneider's actual income, channel(s), analytics, or subscriber counts.
- Contents/quality of the comment-"Claude" guide; any upsell behind it.
- Everygen Wizard/template credit pricing and real-world generation consistency.
- Whether the demo generation happened exactly as edited (reel is edited video).
- His costs (plan tier, auto-refill spend, editor/VA) — i.e., net vs gross.

## 7. Why CLAUDE.md is built the way it is

Each guardrail maps to a finding above: original stories + character/format
rotation → §4 inauthentic/reused policy; disclosure always → §4 label rule;
cadence from credit budget → §2/§3.1 credit math; break-even + stop-loss →
§3 RPM reality; no income promises → claim #1/#7; evidence-keeping packages →
channel-level review + 21-day appeal window.
