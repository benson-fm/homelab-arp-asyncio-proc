"""Read the kernel ARP table and spot changes.

ARP maps IPv4 addresses to MAC addresses on the local network.
Linux exposes the table at /proc/net/arp:

IP address       HW type     Flags       HW address            Mask     Device
192.168.1.1      0x1         0x2         aa:bb:cc:dd:ee:ff     *        eth0
"""


def read_arp_table(path: str = "/proc/net/arp") -> dict[str, str]:
    """Return {ip: mac}. Skip the header line and incomplete entries (mac 00:00:00:00:00:00).

    TODO: implement. Taking `path` as an argument lets you test with a fake file.
    """
    raise NotImplementedError


def diff_arp(old: dict[str, str], new: dict[str, str]) -> list[str]:
    """Return human-readable warnings.

    - IP now maps to a different MAC  -> possible ARP spoofing, log a WARNING
    - new IP appears                  -> log INFO
    TODO: implement.
    """
    raise NotImplementedError
