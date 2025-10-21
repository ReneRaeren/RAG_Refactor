"""Benchmark multiple OpenRouter models for latency, throughput, and output quality."""
from __future__ import annotations

import argparse
import asyncio
import os
from pathlib import Path
import statistics
import time
from dataclasses import dataclass
from typing import Any, List, Optional

import httpx

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
KEY_INFO_URL = "https://openrouter.ai/api/v1/key"
DEFAULT_PROMPT = (
    "Summarize in one short sentence: Renewable biofuels may transform wastewater management."
)


@dataclass(frozen=True)
class ModelConfig:
    name: str
    model_id: str
    env_key: str


MODELS: tuple[ModelConfig, ...] = (
    ModelConfig("glm45", "z-ai/glm-4.5-air:free", "OPENROUTER_KEY_GLM"),
    ModelConfig("llama3_8b", "meta-llama/llama-3.3-8b-instruct:free", "OPENROUTER_KEY_LLAMA"),
    ModelConfig("tongyi_30b", "alibaba/tongyi-deepresearch-30b-a3b:free", "OPENROUTER_KEY_TONGYI"),
)


@dataclass
class RequestResult:
    idx: int
    success: bool = False
    latency: float = 0.0
    text: Optional[str] = None
    error: Optional[str] = None


async def call_model(
    model_id: str,
    api_key: str,
    prompt: str,
    timeout: float,
) -> tuple[bool, float, str | None, str | None]:
    """Call a single model and report success, latency, and response text/error."""
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    payload: dict[str, Any] = {
        "model": model_id,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
    }

    start = time.perf_counter()
    async with httpx.AsyncClient(timeout=timeout) as client:
        try:
            response = await client.post(OPENROUTER_URL, headers=headers, json=payload)
        except Exception as exc:  # pragma: no cover - network/system issues
            latency = time.perf_counter() - start
            return False, latency, None, str(exc)

    latency = time.perf_counter() - start
    if response.status_code != 200:
        return (
            False,
            latency,
            None,
            f"HTTP {response.status_code}: {response.text[:200]}",
        )

    data = response.json()
    content = data.get("choices", [{}])[0].get("message", {}).get("content")
    return True, latency, content, None


async def fetch_key_info(api_key: str, timeout: float = 10.0) -> Optional[dict[str, Any]]:
    """Retrieve key-level credit information from OpenRouter."""
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Accept": "application/json",
    }
    async with httpx.AsyncClient(timeout=timeout) as client:
        try:
            response = await client.get(KEY_INFO_URL, headers=headers)
            response.raise_for_status()
        except Exception as exc:  # pragma: no cover - network/system issues
            print(f"[key-info] Warning: failed to fetch key info - {exc}")
            return None

    data = response.json()
    # Response shape: {"data": {...}}
    if isinstance(data, dict) and isinstance(data.get("data"), dict):
        return data["data"]
    return data if isinstance(data, dict) else None


def summarize_results(model_name: str, run_idx: int, results: List[RequestResult]) -> None:
    successes = [res for res in results if res.success]
    failures = [res for res in results if not res.success]

    if successes:
        latencies = [res.latency for res in successes]
        avg = statistics.fmean(latencies)
        p95 = (
            statistics.quantiles(latencies, n=20)[-1]
            if len(latencies) > 1
            else latencies[0]
        )
        best = min(latencies)
        worst = max(latencies)
        print(
            f"[{model_name}] run {run_idx}: avg {avg:.2f}s | p95 {p95:.2f}s | "
            f"min {best:.2f}s | max {worst:.2f}s | failures {len(failures)}"
        )
    else:
        print(f"[{model_name}] run {run_idx}: no successful calls (failures {len(failures)})")


async def write_markdown(
    output_dir: Path,
    model_name: str,
    run_idx: int,
    results: List[RequestResult],
    prompt: str,
    key_info: Optional[dict[str, Any]],
) -> None:
    """Persist responses and errors to a markdown file for manual inspection."""
    model_dir = output_dir / model_name
    model_dir.mkdir(parents=True, exist_ok=True)
    file_path = model_dir / f"model_output{run_idx}.md"

    lines: List[str] = [
        f"# Benchmark Output - {model_name} (run {run_idx})",
        "",
        f"Prompt: `{prompt}`",
        "",
    ]

    if key_info:
        lines.extend(
            [
                "## Key Info",
                "",
                f"- Label: {key_info.get('label', 'unknown')}",
                f"- Free tier: {key_info.get('is_free_tier', 'unknown')}",
                f"- Limit: {key_info.get('limit')}",
                f"- Limit remaining: {key_info.get('limit_remaining')}",
                f"- Reset cadence: {key_info.get('limit_reset')}",
                f"- Usage (total/daily/weekly/monthly): "
                f"{key_info.get('usage')}/{key_info.get('usage_daily')}/"
                f"{key_info.get('usage_weekly')}/{key_info.get('usage_monthly')}",
                "",
            ]
        )

    lines.extend(
        [
        "| # | Success | Latency (s) | Response / Error |",
        "|---|---------|-------------|------------------|",
        ]
    )

    for res in results:
        success_str = "✅" if res.success else "❌"
        lat_str = f"{res.latency:.2f}"
        content = res.text if res.success else res.error or "unknown error"
        content = content.replace("\n", " ") if content else ""
        lines.append(f"| {res.idx + 1} | {success_str} | {lat_str} | {content} |")

    lines.append("")
    file_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"[{model_name}] run {run_idx}: saved {file_path}")


async def bench_model_run(
    config: ModelConfig,
    iterations: int,
    timeout: float,
    prompt: str,
    concurrent: int,
    output_dir: Path,
    run_idx: int,
    key_info: Optional[dict[str, Any]],
) -> None:
    """Benchmark one model for a single run, collecting results and writing output."""
    api_key = os.environ.get(config.env_key)
    if not api_key:
        print(f"[{config.name}] Skipping - env {config.env_key} not set")
        return

    results: List[RequestResult] = [RequestResult(idx=i) for i in range(iterations)]
    semaphore = asyncio.Semaphore(concurrent)

    async def run_one(idx: int) -> None:
        async with semaphore:
            ok, latency, text, error = await call_model(config.model_id, api_key, prompt, timeout)
        res = results[idx]
        res.success = ok
        res.latency = latency
        res.text = text.strip() if text else None
        res.error = error
        preview = (text or error or "unknown")[:80].replace("\n", " ")
        status = "OK" if ok else "FAIL"
        print(f"[{config.name}] run {run_idx} #{idx+1}: {status} {latency:.2f}s :: {preview!r}")

    await asyncio.gather(*(run_one(i) for i in range(iterations)))
    summarize_results(config.name, run_idx, results)
    await write_markdown(output_dir, config.name, run_idx, results, prompt, key_info)


async def bench_model(
    config: ModelConfig,
    runs: int,
    iterations: int,
    timeout: float,
    prompt: str,
    concurrent: int,
    output_dir: Path,
) -> None:
    api_key = os.environ.get(config.env_key)
    if not api_key:
        print(f"[{config.name}] Skipping - env {config.env_key} not set")
        return

    key_info = await fetch_key_info(api_key)

    for run_idx in range(1, runs + 1):
        print(f"\n=== {config.name} :: run {run_idx}/{runs} ===")
        await bench_model_run(
            config,
            iterations=iterations,
            timeout=timeout,
            prompt=prompt,
            concurrent=concurrent,
            output_dir=output_dir,
            run_idx=run_idx,
            key_info=key_info,
        )


async def main() -> None:
    parser = argparse.ArgumentParser(description="Benchmark OpenRouter free-tier models.")
    parser.add_argument(
        "--iterations",
        type=int,
        default=12,
        help="Requests per run per model (default: 12).",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=30.0,
        help="Per-request timeout in seconds (default: 30.0).",
    )
    parser.add_argument(
        "--prompt",
        type=str,
        default=DEFAULT_PROMPT,
        help="Prompt to send to each model for benchmarking.",
    )
    parser.add_argument(
        "--concurrency",
        type=int,
        default=3,
        help="Number of concurrent requests per model (default: 3).",
    )
    parser.add_argument(
        "--runs",
        type=int,
        default=3,
        help="Number of repeated runs per model (default: 3).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("legacy/bench_outputs"),
        help="Directory to store markdown outputs (default: legacy/bench_outputs/).",
    )
    args = parser.parse_args()

    iterations = max(1, args.iterations)
    concurrency = max(1, args.concurrency)
    runs = max(1, args.runs)

    output_dir = args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    for config in MODELS:
        await bench_model(
            config,
            runs=runs,
            iterations=iterations,
            timeout=args.timeout,
            prompt=args.prompt,
            concurrent=concurrency,
            output_dir=output_dir,
        )


if __name__ == "__main__":
    asyncio.run(main())
