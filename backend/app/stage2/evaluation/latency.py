import time
import statistics

def benchmark(fn, *args, runs=20, warmup=3):
    """
    Accurate latency benchmark for ML / inference functions.
    
    - Uses high‑resolution monotonic clock
    - Excludes cold‑start runs
    - Reports variance
    """

    timings = []

    # ✅ Warm‑up (exclude from metrics)
    for _ in range(warmup):
        fn(*args)

    # ✅ Actual benchmarking
    for _ in range(runs):
        start = time.perf_counter()
        _ = fn(*args)   # ensure execution isn't optimized away
        end = time.perf_counter()
        timings.append((end - start) * 1000)  # ms

    return {
        "avg_latency_ms": round(statistics.mean(timings), 2),
        "min_latency_ms": round(min(timings), 2),
        "max_latency_ms": round(max(timings), 2),
        "std_dev_ms": round(statistics.stdev(timings), 2),
        "runs_measured": runs
    }