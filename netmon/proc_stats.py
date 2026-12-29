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
    return tuple(avgs)
    


def read_meminfo() -> dict[str, int]:
    """
    Return memory values in kB, e.g. {"MemTotal": 8000000, "MemAvailable": ...}.

    Args:
        None
    
    Returns:
        Dictionary with the memory attributes along with the count
    
    
    """
    with open("/proc/meminfo") as f:
        data = f.read().split('\n')
    
    target_values = ("MemTotal", "MemAvailable")
    mem_vals = {}
    for info in data:
        if info:
            name, size = info.split(":")
            if name.strip() in target_values:
                mem_vals[name.strip()] = int(size.strip().split()[0])
    
    return mem_vals
    


def read_net_dev() -> dict[str, dict[str, int]]:
    """
    
    Return rx/tx byte counters per interface, e.g. {"eth0": {"rx_bytes": ..., "tx_bytes": ...}}.

    Args:
        None.
        
    Returns:
        Dictionary with all the interface connections and a dictionary with the receiving and transmitting bytes count
    """
    with open("/proc/net/dev") as f:
        data = f.read().split('\n')[2:]
    
    interfaces = {}
    
    for intf in data:
        intf_fmt = intf.split()
        if intf_fmt:
            interfaces[intf_fmt[0][:-1]] = {"rx_bytes": int(intf_fmt[1]), "tx_bytes": int(intf_fmt[9])}
    
    return interfaces
