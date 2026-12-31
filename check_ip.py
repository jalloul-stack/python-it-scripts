def check_ip(ip):
    if ip.startswith("169.254"):
        return "DHCP problem"
    else:
        return "ip is OK"
check = check_ip("169.254.10.5")
print(check)
