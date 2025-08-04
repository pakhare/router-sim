import netifaces

def get_interface_ip():
    for iface in netifaces.interfaces():
        addrs = netifaces.ifaddresses(iface)
        if netifaces.AF_INET in addrs:
            ip_info = addrs[netifaces.AF_INET][0]
            ip = ip_info['addr']
            if not ip.startswith("127."):
                return iface, ip
    raise RuntimeError("No non-loopback interface with IPv4 address found")
