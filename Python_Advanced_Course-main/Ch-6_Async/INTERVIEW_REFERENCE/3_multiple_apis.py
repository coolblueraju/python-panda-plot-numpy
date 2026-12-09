"""Concurrent API calls using asyncio.gather()."""
import asyncio


async def api_call(url: str, delay: int):
    """Simulate an API call with a delay."""
    print("Fetching data from: ", url)
    await asyncio.sleep(delay)  # Simulate network delay
    print("Data fetched from: ", url)
    return f"{url} data"


async def main():
    # ================================================================
    # INLINE EXPLANATION — asyncio.gather concurrency
    # ================================================================
    # gather schedules all three calls together and waits for every coroutine.
    # The returned tasks list follows coroutine argument order, not completion order.

    tasks = await asyncio.gather(
        api_call("https://api1.com", 2),
        api_call("https://api2.com", 3),
        api_call("https://api3.com", 1),
    )
    print(tasks)  # Print the results of the API calls
    print("All API calls completed.")


asyncio.run(main())
