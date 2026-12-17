# Author       : Robert Dawson
# Creation Date: 17-12-2026
# Description  : Python Script To Parse List Of CIDRs
#                Use sort_cidrs.py to sort the list first and export to cidrs.txt
#                Input and output filenames may be modified as required
#                Output format is CSV
# 
# Usage:
#	python3 parse_cidrs.py

import csv
import ipaddress

input_file = "cidrs.txt"
output_file = "parsed_cidr_ranges.csv"

with open(input_file, "r", encoding="utf-8") as infile:
    cidrs = [line.strip() for line in infile if line.strip()]

with open(output_file, "w", newline="", encoding="utf-8") as outfile:
    writer = csv.writer(outfile)
    writer.writerow(["CIDR", "Start Address", "End Address", "Total Addresses"])
    
    for cidr in cidrs:
        net = ipaddress.ip_network(cidr, strict=False)
        writer.writerow([
            cidr,
            str(net.network_address),
            str(net.broadcast_address),
            net.num_addresses
        ])

print(f"Successfully parsed {len(cidrs)} CIDR blocks to {output_file}")
