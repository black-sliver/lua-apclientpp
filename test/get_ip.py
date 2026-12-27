#!/usr/bin/env python3

import socket

# apclientpp has special handling for localhost, so need a "real" IP
try:
    local_ip = [
        ip for ip in socket.gethostbyname_ex(socket.gethostname())[2] if not ip.startswith("127.") and ip != "::1"
    ][0]
except IndexError:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 53))
        local_ip = s.getsockname()[0]
        s.close()
    except socket.error:
        local_ip = "127.0.0.1"

if __name__ == "__main__":
    print(local_ip)
