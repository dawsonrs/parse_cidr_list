# Author       : Robert Dawson
# Creation Date: 17-12-2026
# Description  : Python Script To Sort List Of CIDRs
# 
# Usage:
# 	python3 sort_cidrs.py < unsorted_cidrs.txt > cidrs.txt
# 	python3 sort_cidrs.py --collapse < unsorted_cidrs.txt > cidrs.txt

import ipaddress
import sys


def sort_cidrs(cidrs: list[str], collapse: bool = False, strict: bool = False) -> list[str]:
    networks = [ipaddress.ip_network(c.strip(), strict=strict) for c in cidrs if c.strip()]
    if collapse:
        networks = list(ipaddress.collapse_addresses(networks))
    else:
        networks.sort()
    return [str(net) for net in networks]


if __name__ == "__main__":
    lines = sys.stdin.read().splitlines()
    for cidr in sort_cidrs(lines, collapse="--collapse" in sys.argv):
        print(cidr)
