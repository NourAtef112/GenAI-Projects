"""
Assignment — Python Concurrency & Async Execution
Name: Noureldin Atef Ragab
"""

import time
import asyncio
import threading


# ---------------- Task 1: Synchronous ----------------
def sync_task(i):
    print("Task", i, "start")
    time.sleep(1)
    print("Task", i, "finish")


def task1():
    start = time.time()
    for i in range(1, 9):
        sync_task(i)
    print("Sync time:", round(time.time() - start, 2), "s")


# ---------------- Task 2: Async without gather ----------------
async def async_task(i):
    print("Task", i, "start")
    await asyncio.sleep(1)
    print("Task", i, "finish")


async def task2():
    start = time.time()
    for i in range(1, 9):
        await async_task(i)
    print("Async sequential time:", round(time.time() - start, 2), "s")


# ---------------- Task 3: Async with gather ----------------
async def task3():
    start = time.time()
    await asyncio.gather(*[async_task(i) for i in range(1, 9)])
    print("Async gather time:", round(time.time() - start, 2), "s")


# ---------------- Helper for Tasks 4-6 ----------------
async def ticker():
    for i in range(10):
        print("tick", i)
        await asyncio.sleep(0.2)


def heavy_cpu():
    total = 0
    for i in range(30_000_000):
        total += i * i
    return total


# ---------------- Task 4: Blocking the event loop ----------------
async def task4():
    t = asyncio.create_task(ticker())
    await asyncio.sleep(0.5)
    print("heavy start")
    heavy_cpu()  # blocks: ticker stops printing
    print("heavy end")
    await t


# ---------------- Task 5: Yielding with sleep(0) ----------------
async def heavy_cpu_yield():
    total = 0
    for i in range(30_000_000):
        total += i * i
        if i % 100_000 == 0:
            await asyncio.sleep(0)  # let the ticker run
    return total


async def task5():
    t = asyncio.create_task(ticker())
    await asyncio.sleep(0.5)
    print("heavy start")
    await heavy_cpu_yield()
    print("heavy end")
    await t


# ---------------- Task 6: asyncio.to_thread ----------------
async def task6():
    t = asyncio.create_task(ticker())
    await asyncio.sleep(0.5)
    print("heavy start")
    await asyncio.to_thread(heavy_cpu)  # runs in another thread
    print("heavy end")
    await t


# ---------------- Task 7: Race condition ----------------
counter = 0
lock = threading.Lock()


def add_no_lock():
    global counter
    for _ in range(1000):
        value = counter
        time.sleep(0)  # force a thread switch
        counter = value + 1


def add_with_lock():
    global counter
    for _ in range(1000):
        with lock:
            value = counter
            time.sleep(0)
            counter = value + 1


def run_threads(func):
    global counter
    counter = 0
    threads = [threading.Thread(target=func) for _ in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return counter


def task7():
    print("Expected:", 5 * 1000)
    print("Without lock:", run_threads(add_no_lock))
    print("With lock:", run_threads(add_with_lock))


# ---------------- Task 8: Async + threads + lock ----------------
total = 0


def worker(i):
    global total
    print("worker", i, "computing")
    result = sum(range(3_000_000))
    for _ in range(500):
        with lock:
            total += 1
    return result


async def task8():
    t = asyncio.create_task(ticker())
    results = await asyncio.gather(*[asyncio.to_thread(worker, i) for i in range(1, 5)])
    await t
    print("Results:", results)
    print("Total:", total, "(expected 2000)")


# ---------------- Run ----------------
print("\n--- Task 1 ---")
task1()
print("\n--- Task 2 ---")
asyncio.run(task2())
print("\n--- Task 3 ---")
asyncio.run(task3())
print("\n--- Task 4 ---")
asyncio.run(task4())
print("\n--- Task 5 ---")
asyncio.run(task5())
print("\n--- Task 6 ---")
asyncio.run(task6())
print("\n--- Task 7 ---")
task7()
print("\n--- Task 8 ---")
asyncio.run(task8())
