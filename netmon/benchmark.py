"""Compares sequential and concurrent checks against 20 dead hosts"""

import asyncio
import time
from netmon import checks

TARGETS = [{"name": f"dead-{i}", "host": "192.0.2.1", "port": 22} for i in range(20)]

async def main():
    start = time.perf_counter()
    for t in TARGETS:
        await checks.tcp_check(t["host"], t["port"])
    print(f"sequential: {time.perf_counter() - start:.2f}s")
    
    start = time.perf_counter()
    await checks.check_all(TARGETS)
    print(f"concurrent: {time.perf_counter() - start:.2f}s")
    
asyncio.run(main())