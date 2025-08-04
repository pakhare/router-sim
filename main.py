from router.interface import get_interface_ip
from router.packet_handler import start_sniffing
from router.logger import log_info

if __name__ == "__main__":
    iface, ip = get_interface_ip()
    log_info(f"Router started on {iface} with IP {ip}")
    start_sniffing(iface)
