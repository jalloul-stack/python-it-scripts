def check_ip(ip):
  if ip.startswith("169.254"):
    return "DHCP problem"
  else:
    return "ip is OK"
