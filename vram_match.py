#!/usr/bin/env python3
"""
open-model-vram-cli (FastGPU)
Zero-dependency Python 3 CLI to size VRAM requirements for any open-weight
Hugging Face model and match it against live, verified in-stock cloud GPUs.

Powered by the free, keyless FastGPU API (https://fastgpu.co/docs).
MIT License.
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

API_BASE = "https://fastgpu.co/api/v1/match"


def fetch_match(
    model: str | None,
    vram_gb: float | None,
    precision: str | None,
    context: int | None,
    budget: float | None,
    duration_hours: float | None,
    engram_placement: str | None,
    signup_credit: bool,
    rent_now: bool,
    limit: int,
) -> dict:
    params: dict[str, str] = {"limit": str(limit), "order": "recommended"}
    if model:
        params["model"] = model
    if vram_gb is not None:
        params["vram_gb"] = str(vram_gb)
    if precision:
        norm = {"q4": "int4", "fp4": "int4", "fp8": "int8", "bf16": "fp16"}.get(precision.lower(), precision.lower())
        params["precision"] = norm
    if context is not None:
        params["context_tokens"] = str(context)
    if budget is not None:
        params["budget_usd_hr"] = str(budget)
    if duration_hours is not None:
        params["duration_hours"] = str(duration_hours)
    if engram_placement:
        params["engram_placement"] = engram_placement
    if signup_credit:
        params["signup_credit"] = "true"
    if rent_now:
        params["rent_now"] = "true"

    url = f"{API_BASE}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "open-model-vram-cli/1.0 (+https://fastgpu.co/vram-calculator)",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "ignore")
        sys.stderr.write(f"FastGPU API error ({exc.code}): {body[:300]}\n")
        sys.exit(1)
    except urllib.error.URLError as exc:
        sys.stderr.write(f"Network error contacting fastgpu.co: {exc.reason}\n")
        sys.exit(1)


def render_rows(title: str, rows: list[dict], limit: int) -> None:
    print(f"\n{title}")
    print(f"{'GPU':<22} {'Provider':<14} {'$/hr':>7} {'Tok/s':>6} {'Stock':<10} Rent URL")
    print("-" * 108)
    for m in rows[:limit]:
        cnt = m.get("gpu_count") or 1
        gpu_label = f"{cnt}x {m.get('gpu', '?')}" if cnt > 1 else str(m.get("gpu", "?"))
        prov = str(m.get("provider_label") or m.get("provider") or "?")
        price = m.get("effective_usd_hr")
        price_str = f"${float(price):.2f}" if price is not None else "n/a"
        tps = m.get("tokens_per_sec")
        tps_str = f"{int(tps)}" if tps is not None else "-"
        stock = str(m.get("availability") or "listed")
        url = str(m.get("rent_url") or m.get("page_url") or "")
        print(f"{gpu_label:<22} {prov:<14} {price_str:>7} {tps_str:>6} {stock:<10} {url}")


def render_output(data: dict, model_arg: str | None, rent_now: bool, limit: int) -> None:
    wl = data.get("workload") or {}
    interp = wl.get("interpretation") or model_arg or "Custom VRAM workload"
    vram = wl.get("vram_required_gb")
    prec = wl.get("precision")
    ctx = wl.get("context_tokens")
    calc_url = wl.get("vram_calculator_url")

    print(f"Workload : {interp}")
    if vram is not None:
        parts = [f"{vram} GB VRAM required"]
        if prec:
            parts.append(f"precision={prec}")
        if ctx:
            parts.append(f"context={ctx}")
        print(f"Sizing   : {', '.join(parts)}")

    bookable = (data.get("rent_now") or {}).get("bookable") or []
    matches = data.get("matches") or []

    if rent_now and bookable:
        render_rows("Verified in-stock GPUs (rent now):", bookable, limit)
    elif matches:
        render_rows("Best matching cloud GPUs:", matches, limit)
    else:
        print("\nNo matching GPU offers found for these constraints.")

    if calc_url:
        print(f"\nInteractive VRAM breakdown : {calc_url}")
    credit = data.get("new_account_credit_match")
    if credit:
        nc = credit.get("new_account_credit") or {}
        cnt = credit.get("gpu_count") or 1
        gpu_label = f"{cnt}x {credit.get('gpu', '?')}" if cnt > 1 else str(credit.get("gpu", "?"))
        print(
            f"New-account starter credit : {gpu_label} on {credit.get('provider_label')} "
            f"(${credit.get('effective_usd_hr')}/hr, ${nc.get('usd')} credit) -> {credit.get('rent_url')}"
        )
    if model_arg and "/" in model_arg:
        print(f"Live Markdown SVG badge    : ![VRAM](https://fastgpu.co/badge/model/{model_arg}.svg)")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="vram-match",
        description="Size VRAM for any open-weight Hugging Face model and match live cloud GPU prices.",
    )
    parser.add_argument(
        "model",
        nargs="?",
        help="Hugging Face repo ID or model slug (e.g. mistralai/NemoChonk-Nano-95B-A7B-Preview, deepseek-ai/DeepSeek-V4.1-Flash-1214)",
    )
    parser.add_argument("--vram", type=float, dest="vram_gb", help="Required VRAM in GB (alternative to model)")
    parser.add_argument(
        "--precision",
        choices=["fp16", "bf16", "fp8", "int8", "q4", "int4", "fp4"],
        help="Weight precision / quantization",
    )
    parser.add_argument("--context", type=int, help="Context length in tokens (e.g. 8192, 32768)")
    parser.add_argument("--budget", type=float, help="Maximum hourly budget in USD (e.g. 1.50)")
    parser.add_argument("--duration-hours", type=float, dest="duration_hours", help="Expected job runtime in hours (calculates billed total)")
    parser.add_argument(
        "--engram-placement",
        choices=["gpu", "host"],
        dest="engram_placement",
        help="For Engram models (DeepSeek-V4.1): keep Engram tables on gpu (default) or offload to host RAM",
    )
    parser.add_argument(
        "--signup-credit",
        action="store_true",
        default=False,
        dest="signup_credit",
        help="Include verified new-account starter credit options alongside matches",
    )
    parser.add_argument(
        "--rent-now",
        action="store_true",
        default=False,
        help="Show verified in-stock, immediately rentable cloud GPUs",
    )
    parser.add_argument("--limit", type=int, default=6, help="Maximum GPU matches to display (default: 6)")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Print raw JSON response")

    args = parser.parse_args(argv)
    if not args.model and args.vram_gb is None:
        parser.error("Provide either a Hugging Face model ID (e.g. mistralai/NemoChonk-Nano-95B-A7B-Preview) or --vram <GB>.")

    data = fetch_match(
        model=args.model,
        vram_gb=args.vram_gb,
        precision=args.precision,
        context=args.context,
        budget=args.budget,
        duration_hours=args.duration_hours,
        engram_placement=args.engram_placement,
        signup_credit=args.signup_credit,
        rent_now=args.rent_now,
        limit=args.limit,
    )
    if args.as_json:
        print(json.dumps(data, indent=2))
    else:
        render_output(data, args.model, args.rent_now, args.limit)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
