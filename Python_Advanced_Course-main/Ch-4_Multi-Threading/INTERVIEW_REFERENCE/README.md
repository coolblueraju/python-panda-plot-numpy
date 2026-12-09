# Chapter 4 — Multi-Threading Interview Reference

## Key concepts
- `ThreadPoolExecutor` manages and reuses worker threads.
- `executor.map()` submits work and returns results in input order.
- Threads are useful for I/O-bound work; Python's GIL limits CPU-bound parallelism.
- `time.sleep()` releases the thread for sleeping and demonstrates concurrency.
- `max_workers=5` allows up to five URLs to run concurrently.

## Expected behavior
The function prints fetching messages, waits five seconds, then prints completion. Five workers may overlap, so total time is roughly five seconds rather than five times five seconds.

## Run
```powershell
python Ch-4_Multi-Threading/INTERVIEW_REFERENCE/1_multi-threading.py
```
