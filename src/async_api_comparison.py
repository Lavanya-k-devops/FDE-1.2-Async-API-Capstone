"""
FDE Level 1.2 – Advanced Python & Async
Mini-capstone: Sequential vs Concurrent Mock API Execution

Run:
    python src/async_api_comparison.py

This project uses simulated API calls (asyncio.sleep), not live external APIs.
"""

import asyncio
import time
from typing import Any


async def fetch_api(endpoint: str) -> dict[str, Any]:
    """Simulate an asynchronous API request and return a response."""
    print(f"Calling {endpoint}")
    await asyncio.sleep(1)  # Simulates non-blocking network wait
    return {
        "endpoint": endpoint,
        "status": "success",
        "data": f"Response from {endpoint}",
    }


async def run_sequential(endpoints: list[str]) -> tuple[list[dict[str, Any]], float]:
    """Call endpoints one after another and record the elapsed time."""
    print("\n--- Sequential Execution ---")
    results = []
    start = time.perf_counter()

    for endpoint in endpoints:
        try:
            results.append(await fetch_api(endpoint))
        except Exception as exc:
            results.append({
                "endpoint": endpoint,
                "status": "failed",
                "error": str(exc),
            })

    elapsed = time.perf_counter() - start
    return results, elapsed


async def run_concurrent(endpoints: list[str]) -> tuple[list[dict[str, Any]], float]:
    """Schedule all endpoint calls together and collect every outcome."""
    print("\n--- Concurrent Execution ---")
    start = time.perf_counter()

    tasks = [fetch_api(endpoint) for endpoint in endpoints]
    outcomes = await asyncio.gather(*tasks, return_exceptions=True)

    results = []
    for endpoint, outcome in zip(endpoints, outcomes):
        if isinstance(outcome, Exception):
            results.append({
                "endpoint": endpoint,
                "status": "failed",
                "error": str(outcome),
            })
        else:
            results.append(outcome)

    elapsed = time.perf_counter() - start
    return results, elapsed


def count_successes(results: list[dict[str, Any]]) -> int:
    """Count successful responses."""
    return sum(item.get("status") == "success" for item in results)


async def main() -> None:
    endpoints = [f"API_{number}" for number in range(1, 11)]

    sequential_results, sequential_time = await run_sequential(endpoints)
    concurrent_results, concurrent_time = await run_concurrent(endpoints)

    sequential_success = count_successes(sequential_results)
    concurrent_success = count_successes(concurrent_results)

    print("\n========== FINAL REPORT ==========")
    print(f"Total API Endpoints: {len(endpoints)}")

    print("\nSequential Execution:")
    print(f"Successful APIs: {sequential_success}/{len(endpoints)}")
    print(f"Execution Time: {sequential_time:.2f} seconds")

    print("\nConcurrent Execution:")
    print(f"Successful APIs: {concurrent_success}/{len(endpoints)}")
    print(f"Execution Time: {concurrent_time:.2f} seconds")

    if concurrent_time > 0:
        print(f"\nPerformance Improvement: {sequential_time / concurrent_time:.2f}x faster")

    if sequential_success == len(endpoints) and concurrent_success == len(endpoints):
        print("\nValidation: PASSED – all API calls succeeded in both modes.")
    else:
        print("\nValidation: FAILED – one or more API calls did not succeed.")

    print("\nNote: These are simulated API calls; timings can vary by environment.")


if __name__ == "__main__":
    asyncio.run(main())
