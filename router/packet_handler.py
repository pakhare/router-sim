from scapy.all import sniff, IP
from router.routing_table import get_next_hop
from router.logger import log_warning, log_info

def process_packet(pkt):
    if IP in pkt:
        dst_ip = pkt[IP].dst
        next_hop = get_next_hop(dst_ip)
        if next_hop:
            log_info(f"Forwarding packet to {dst_ip} via {next_hop}")
        else:
            log_warning(f"[ROUTE] No route to {dst_ip}")

def start_sniffing(iface):
    sniff(iface=iface, prn=process_packet, store=0)
