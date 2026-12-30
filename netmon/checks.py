"""Check many hosts at the same time with asyncio.

Network checks spend almost all their time waiting, so one thread can
run dozens of them concurrently by switching while each one waits.
"""
import asyncio
import time


async def tcp_check(host: str, port: int, timeout: float = 2.0) -> tuple[bool, float]:
    """
    Try to open a TCP connection.

    Args:
      host - host to connect to
      port - port to connect to 
      timeout - time to wait for connection to run
    
    Returns:
      A tuple with whether the host is up along with the amount of time it took.
      In the case of an exception it returns false along with the alotted time 
      for timeout 
    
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
    """
    Run tcp_check for every target concurrently.

    Args:
      targets - A list of dictionaries that contain the information of all the 
      devices to check
      
    Returns:
      The targets dictionary that includes the addition of whether the device 
      is up and its latency.
    
    """
    coros = []
    for dev in targets:
      coros.append(tcp_check(dev["host"], dev["port"]))
    
    results = await asyncio.gather(*coros)
    
    for i in range(len(targets)):
      targets[i]["up"] = results[i][0]
      targets[i]["latency"] = results[i][1]
    
    return targets
    
