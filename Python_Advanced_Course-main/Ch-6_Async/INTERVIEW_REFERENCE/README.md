# Chapter 6 — Async/Await Interview Reference

## Concepts
- A coroutine function is declared with `async def`.
- `await` pauses until an awaited coroutine or future completes.
- `asyncio.run()` starts the event loop for the top-level coroutine.
- `asyncio.gather()` schedules and awaits multiple coroutines concurrently.
- `asyncio.sleep()` is non-blocking; `time.sleep()` blocks the event loop.
- Always await coroutines, create tasks, or use `asyncio.gather()`.

## Run
```powershell
python Ch-6_Async/INTERVIEW_REFERENCE/1_basics.py
python Ch-6_Async/INTERVIEW_REFERENCE/2_await_api.py
python Ch-6_Async/INTERVIEW_REFERENCE/3_multiple_apis.py
python Ch-6_Async/INTERVIEW_REFERENCE/4_multiple_tasks.py
```
