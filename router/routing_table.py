# Simple mock routing table
routing_table = {
    "192.168.238.0/24": "direct",
    "192.168.1.100": "192.168.1.100",
    "8.8.8.8": "192.168.1.1",
}

import ipaddress

def get_next_hop(dst_ip):
    for subnet, next_hop in routing_table.items():
        if ipaddress.ip_address(dst_ip) in ipaddress.ip_network(subnet):
            return next_hop
    return None
