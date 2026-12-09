"""Await a simulated API call. Shows await propagating the returned value."""
import asyncio


async def api_call():
    await asyncio.sleep(3)
    return "orders data"


async def execute():
    print("Executing API Call")
    result = await api_call()
    print("Data Fetched: ", result)


# ================================================================
# INLINE EXPLANATION — Awaiting one coroutine
# ================================================================
# api_call is suspended for three seconds; meanwhile the event loop can run other work.
# await receives and stores the returned string in result.

asyncio.run(execute())
