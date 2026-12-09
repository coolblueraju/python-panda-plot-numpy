"""Async basics. Expected: Hello, wait three seconds, World."""
import asyncio


# ================================================================
# INLINE EXPLANATION — Async coroutine basics
# ================================================================
# `async def` creates a coroutine function.
# `await asyncio.sleep(3)` yields control for three seconds without blocking other tasks.
# `asyncio.run(main())` starts the event loop and runs main until completion.

async def main():
    print("Hello")
    await asyncio.sleep(3)
    print("World")


asyncio.run(main())
