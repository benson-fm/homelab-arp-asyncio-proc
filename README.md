# netmon

A small network and system monitor for my homelab (Raspberry Pi 5 + Oracle VM on Tailscale).
It checks hosts concurrently with asyncio, reads system stats straight from `/proc`,
watches the ARP table for changes, and exposes everything to Prometheus/Grafana.

![Grafana dashboard](docs/dashboard.png)

## What it does
- Concurrent TCP health checks with timeouts (asyncio)
- Load, memory and network counters from `/proc` (no psutil)
- ARP table monitoring from `/proc/net/arp`, warning when an IP's MAC changes
- Runs as a systemd service; metrics on `:9105/metrics`

## Run it
    python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
    cp config.example.toml config.toml   # add your hosts
    .venv/bin/python -m netmon.main

## What I learned
<!-- Write these in your own words. This is the section engineers will read. -->
- **/proc:**
- **ARP:**
- **asyncio:** (include your timing: N hosts concurrent vs sequential)

## Next steps
<!-- e.g. alert rules, ICMP checks, tests for the parsers -->
