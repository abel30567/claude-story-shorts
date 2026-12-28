#!/usr/bin/env python3
"""Story Shorts economics calculator (stdlib only).

Defaults are the facts checked 2026-12-27 (see ../research.md):
- RPM bands per 1,000 engaged views: $0.07 / $0.20 typical, $0.328 US median
  (AIR Media-Tech, 274 channels, 2026-09-16).
- Everygen plans: Starter 200 credits, Pro 500, Creator 1,000 per month.
- A 40-55s story Short at ~4s/clip and ~7 credits/clip (480p estimate)
  costs ~70-98 credits; default 84.

Examples:
  python3 tools/economics.py
  python3 tools/economics.py --views 5000000 --target 10000
  python3 tools/economics.py --credits-per-video 98 --plan-price 49 --plan-credits 1000
"""
import argparse
import math
import sys

PLANS = [
    # name, credits/mo, monthly-billed $, annual-billed $/mo (2026-12-27)
    ("Starter", 200, 24, 9),
    ("Pro", 500, 49, 19),
    ("Creator", 1000, 139, 49),
]
DEFAULT_RPMS = [0.07, 0.20, 0.328]


def earnings(views, rpm):
    """Revenue for `views` engaged views at `rpm` dollars per 1,000."""
    return views / 1000.0 * rpm


def views_needed(target, rpm):
    """Engaged views needed to earn `target` dollars at `rpm`."""
    if rpm <= 0:
        raise ValueError("rpm must be positive")
    return target / rpm * 1000.0


def videos_per_plan(plan_credits, credits_per_video):
    """Whole videos a plan funds (floor; partial videos don't publish)."""
    if credits_per_video <= 0:
        raise ValueError("credits_per_video must be positive")
    return plan_credits // credits_per_video


def cost_per_video(plan_price, plan_credits, credits_per_video):
    vids = videos_per_plan(plan_credits, credits_per_video)
    if vids == 0:
        return math.inf
    return plan_price / vids


def break_even_views(cost, rpm):
    """Engaged views one video needs to cover `cost` dollars."""
    return views_needed(cost, rpm)


def fmt_money(x):
    return f"${x:,.2f}" if abs(x) < 10000 else f"${x:,.0f}"


def fmt_views(x):
    if x >= 1_000_000:
        return f"{x/1_000_000:,.1f}M"
    if x >= 1_000:
        return f"{x/1_000:,.1f}K"
    return f"{x:,.0f}"


def main(argv=None):
    p = argparse.ArgumentParser(
        description="YouTube Shorts story-channel economics: earnings scenarios, "
                    "views needed for a target, videos per Everygen plan, break-even.")
    p.add_argument("--views", type=float, default=1_000_000,
                   help="engaged views to price (default 1,000,000)")
    p.add_argument("--target", type=float, default=61866,
                   help="monthly income target in $ (default 61866, the reel's claim)")
    p.add_argument("--rpms", type=float, nargs="+", default=DEFAULT_RPMS,
                   help="RPM values $/1k engaged views (default 0.07 0.20 0.328)")
    p.add_argument("--credits-per-video", type=int, default=84,
                   help="all-in credits per video (default 84; 70-98 estimated)")
    p.add_argument("--videos-per-month", type=int, default=90,
                   help="cadence to cost out (default 90 = 'a few every day')")
    args = p.parse_args(argv)

    print("== Earnings scenarios ==")
    for rpm in args.rpms:
        print(f"  {fmt_views(args.views)} engaged views @ RPM ${rpm:.3f} "
              f"-> {fmt_money(earnings(args.views, rpm))}")

    print(f"\n== Engaged views needed for {fmt_money(args.target)}/month ==")
    for rpm in args.rpms:
        print(f"  @ RPM ${rpm:.3f}: {fmt_views(views_needed(args.target, rpm))} views/month")

    print(f"\n== Videos per Everygen plan @ {args.credits_per_video} credits/video "
          f"(plans checked 2026-12-27) ==")
    for name, credits, monthly, annual in PLANS:
        vids = videos_per_plan(credits, args.credits_per_video)
        print(f"  {name:<8} {credits:>5} cr  ${monthly}/mo (${annual} annual) "
              f"-> {vids} videos/mo, cost/video {fmt_money(cost_per_video(annual, credits, args.credits_per_video))} annual / "
              f"{fmt_money(cost_per_video(monthly, credits, args.credits_per_video))} monthly")

    need = args.videos_per_month * args.credits_per_video
    print(f"\n== Cadence check ==")
    print(f"  {args.videos_per_month} videos/month needs ~{need:,} credits/month "
          f"(top listed plan: 1,000)")

    print("\n== Break-even engaged views per video (annual billing) ==")
    for name, credits, monthly, annual in PLANS:
        c = cost_per_video(annual, credits, args.credits_per_video)
        cells = " | ".join(f"RPM ${r:.3f}: {fmt_views(break_even_views(c, r))}"
                            for r in args.rpms)
        print(f"  {name:<8} cost/video {fmt_money(c)} -> {cells}")

    print("\nNote: engaged views, not public view counts. RPM source: AIR Media-Tech "
          "2026-09-16. Credit/video is an estimate; measure your real cost.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
