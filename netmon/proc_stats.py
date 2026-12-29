"""Read system stats straight from /proc (no psutil).

/proc is a virtual filesystem: the kernel generates these files in memory
when you read them. Nothing here is stored on disk or survives a reboot.
"""


def read_loadavg() -> tuple[float, float, float]:
    """Return the 1, 5 and 15 minute load averages.

    /proc/loadavg looks like:  0.42 0.35 0.30 1/512 12345
    TODO: open the file, split on whitespace, convert the first 3 fields.
    """
    raise NotImplementedError


def read_meminfo() -> dict[str, int]:
    """Return memory values in kB, e.g. {"MemTotal": 8000000, "MemAvailable": ...}.

    Lines look like:  MemTotal:        8000000 kB
    TODO: split each line on ":" and parse the number. You only need
    MemTotal and MemAvailable for the metrics.
    """
    raise NotImplementedError


def read_net_dev() -> dict[str, dict[str, int]]:
    """Return rx/tx byte counters per interface, e.g. {"eth0": {"rx_bytes": ..., "tx_bytes": ...}}.

    The first 2 lines are headers. After that:
      eth0: 123456 789 0 0 0 0 0 0 654321 456 0 0 0 0 0 0
    Field 0 after the colon is rx_bytes, field 8 is tx_bytes.
    TODO: skip the headers, split on ":" then whitespace.
    Question to answer in your README: why do these counters reset on reboot?
    """
    raise NotImplementedError
