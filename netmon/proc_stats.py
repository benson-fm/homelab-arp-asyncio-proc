"""Read system stats straight from /proc (no psutil).

/proc is a virtual filesystem: the kernel generates these files in memory
when you read them. Nothing here is stored on disk or survives a reboot.
"""


def read_loadavg() -> tuple[float, float, float]:
    """
        Return the 1, 5 and 15 minute load averages.
        
        Args:
            None
        
        Returns:
            A tuple with 3 floats of the load averages 
    """
    with open("/proc/loadavg") as f:
        data = f.read()
    avgs = [float(x) for x in data.split()[:3]]
    la_1, la_5, la_15 = avgs[0], avgs[1], avgs[2]
    loads = tuple((la_1, la_5, la_15)) 
    return loads
    


def read_meminfo() -> dict[str, int]:
    """
    Return memory values in kB, e.g. {"MemTotal": 8000000, "MemAvailable": ...}.

    Args:
        None
    
    Returns:
        Dictionary with the memory attributes along with the count
    
    
    """
    with open("/proc/meminfo") as f:
        data = f.read().split()[:9]
    
    memory_values = {
        "MemTotal": int(data[1]),
        "MemAvailable": int(data[7])
    }
    
    return memory_values
    


def read_net_dev() -> dict[str, dict[str, int]]:
    """Return rx/tx byte counters per interface, e.g. {"eth0": {"rx_bytes": ..., "tx_bytes": ...}}.

    The first 2 lines are headers. After that:
      eth0: 123456 789 0 0 0 0 0 0 654321 456 0 0 0 0 0 0
    Field 0 after the colon is rx_bytes, field 8 is tx_bytes.
    TODO: skip the headers, split on ":" then whitespace.
    Question to answer in your README: why do these counters reset on reboot?
    """
    raise NotImplementedError
