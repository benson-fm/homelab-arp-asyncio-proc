"""Entry point: collect stats every interval and expose them for Prometheus."""
import asyncio
import logging
import tomllib

from prometheus_client import Gauge, start_http_server

from netmon import arp, checks, proc_stats

log = logging.getLogger("netmon")

HOST_UP = Gauge("netmon_host_up", "1 if host answered", ["name"])
HOST_LATENCY = Gauge("netmon_host_latency_seconds", "TCP connect latency", ["name"])
LOAD1 = Gauge("netmon_load1", "1-minute load average")
MEM_AVAILABLE = Gauge("netmon_mem_available_kb", "MemAvailable from /proc/meminfo")
ARP_ENTRIES = Gauge("netmon_arp_entries", "Entries in the ARP table")


async def run(config: dict) -> None:
    interval = config.get("interval_seconds", 15)
    previous_arp: dict[str, str] = {}

    while True:
        results = await checks.check_all(config["targets"])
    
        for item in results:
            HOST_UP.labels(name=item["name"]).set(item["up"])
            HOST_LATENCY.labels(name=item["name"]).set(item["latency"])
        
        LOAD1.set(proc_stats.read_loadavg()[0])
        MEM_AVAILABLE.set(proc_stats.read_meminfo()["MemAvailable"])
        
        current_arp = arp.read_arp_table()
        arp.diff_arp(previous_arp, current_arp)
        ARP_ENTRIES.set(len(current_arp))
        previous_arp = current_arp
        
        await asyncio.sleep(interval)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    with open("config.toml", "rb") as f:
        config = tomllib.load(f)
    start_http_server(config.get("metrics_port", 9105))
    log.info("serving metrics on :%s/metrics", config.get("metrics_port", 9105))
    asyncio.run(run(config))


if __name__ == "__main__":
    main()
