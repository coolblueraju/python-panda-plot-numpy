"""Task coordination reference.
Warning: time.sleep(5) blocks the event loop. asyncio.sleep(4) is a coroutine
and must be awaited; otherwise it creates no delay in this example.
"""
import asyncio
import time


async def api_call(url: str, delay: int = 3):
    print("Fetching data from: ", url)
    await asyncio.sleep(delay)
    print("Data fetched from: ", url)


async def execution():
    time.sleep(5)
    print("Execution Completed")


async def transformation():
    await asyncio.sleep(4)
    print("Transformation Completed")


async def main():
    # ================================================================
    # INLINE EXPLANATION — Multiple async tasks
    # ================================================================
    # gather starts all coroutine tasks together.
    # time.sleep() blocks the event loop; use await asyncio.sleep() for non-blocking delay.

    await asyncio.gather(
        api_call("https://api1.com"),
        execution(),
        transformation(),
    )
    print("All API calls completed.")


asyncio.run(main())
