# Async and Sync Functions

**Assignment: Python Concurrency & Async Execution**

| Task | Concept |
|---|---|
| 1 | Synchronous execution: 8 tasks × 1 s ≈ 8 s |
| 2 | Async tasks awaited one by one, still ≈ 8 s |
| 3 | `asyncio.gather`: tasks run concurrently, ≈ 1 s |
| 4 | CPU-heavy work blocks the event loop, so the ticker stops |
| 5 | Yielding with `await asyncio.sleep(0)` lets the ticker run |
| 6 | `asyncio.to_thread` moves the CPU work off the event loop |
| 7 | Race condition with threads, fixed with `threading.Lock` |
| 8 | Async + threads + lock combined |

## Run

```bash
python concurrency_assignment.py
```
