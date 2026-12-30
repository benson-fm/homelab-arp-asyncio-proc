"""Read the kernel ARP table and spot changes.

ARP maps IPv4 addresses to MAC addresses on the local network.
Linux exposes the table at /proc/net/arp:

IP address       HW type     Flags       HW address            Mask     Device
192.168.1.1      0x1         0x2         aa:bb:cc:dd:ee:ff     *        eth0
"""

import logging

log = logging.getLogger(__name__)


def read_arp_table(path: str = "/proc/net/arp") -> dict[str, str]:
    """
    Return {ip: mac}. Skip the header line and incomplete entries (mac 00:00:00:00:00:00).

    Args:
        path: THis is the path to the arp file 
    
    Returns:
        A dictionary with the ip as the key and the MAC address as the value
    """
    with open(path) as f:
        data = f.read().split('\n')[1:]
    
    arp_table = {}
    
    for ent in data:
        ent_fmt = ent.split()
        if ent_fmt and ent_fmt[2] != '0x0':
            arp_table[ent_fmt[0]] = ent_fmt[3]
    
    return arp_table 


def diff_arp(old: dict[str, str], new: dict[str, str]) -> None:
    """
    Return human-readable warnings.

    - IP now maps to a different MAC  -> possible ARP spoofing, log a WARNING
    - new IP appears                  -> log INFO
    
    Args:
        old - the previous mapping of ip and MAC addresses
        new - the new mapping of ip nad MAC addresses
    
    Returns:
        Prints logs of possible ARP spoofing or if a new IP was added
    """
    
    for ent in new:
        if ent in old and old[ent] != new[ent]:
            log.warning("possible ARP spoofing detected, ip: %s, old MAC: %s, new MAC: %s", ent, old[ent], new[ent]) 
        elif ent not in old:
            log.info("new IP added, ip: %s, MAC: %s", ent, new[ent])
