"""Check many hosts at the same time with asyncio.

Network checks spend almost all their time waiting, so one thread can
run dozens of them concurrently by switching while each one waits.
"""
import asyncio
import time


async def tcp_check(host: str, port: int, timeout: float = 2.0) -> tuple[bool, float]:
    """Try to open a TCP connection. Return (is_up, latency_seconds).

    Hints:
      - asyncio.open_connection(host, port) returns (reader, writer)
      - wrap it in asyncio.wait_for(..., timeout) so a dead host can't hang you
      - close cleanly: writer.close(); await writer.wait_closed()
      - time it with time.perf_counter()
    TODO: implement. Catch OSError and asyncio.TimeoutError -> (False, timeout).
    """
    try:
      
      start = time.perf_counter()
      r, w = await asyncio.wait_for(asyncio.open_connection(host, port), timeout)
      end = time.perf_counter()
      
      w.close()
      await w.wait_closed()
      
      return (True, end - start)
    
    except (OSError, asyncio.TimeoutError):
      return (False, timeout)

async def check_all(targets: list[dict]) -> list[dict]:
    """Run tcp_check for every target concurrently.

    targets look like [{"name": "pi", "host": "100.x.x.x", "port": 22}, ...]
    TODO: build a list of coroutines and await asyncio.gather(*coros).
    Return the targets with "up" and "latency" added.
    Experiment: time this with 20 targets vs a plain for-loop. Put the numbers in your README.
    """
    coros = []
    for dev in targets:
      coros.append(tcp_check(dev["host"], dev["port"]))
    
    results = await asyncio.gather(*coros)
    
    for i in range(len(targets)):
      targets[i]["up"] = results[i][0]
      targets[i]["latency"] = results[i][1]
    
    return targets
    
