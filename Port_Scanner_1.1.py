import socket

def port_scanner(ip,port_n):
    target = ip
    port = port_n

    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )
    print("socket wurde erstellt")

    client.settimeout(2)

    try:
        client.connect((target, port))
        return f"port {port} is open"

    except (socket.timeout, ConnectionRefusedError,OSError):
            return f"port {port} is closed"

    finally:
        client.close()


common_ports = {
    20: "FTP-DATA",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    67: "DHCP",
    68: "DHCP",
    69: "TFTP",
    80: "HTTP",
    110: "POP3",
    123: "NTP",
    135: "MS-RPC",
    137: "NetBIOS",
    138: "NetBIOS",
    139: "NetBIOS",
    143: "IMAP",
    161: "SNMP",
    162: "SNMP-Trap",
    389: "LDAP",
    443: "HTTPS",
    445: "SMB",
    465: "SMTPS",
    587: "SMTP-Submission",
    636: "LDAPS",
    993: "IMAPS",
    995: "POP3S",
    1433: "MSSQL",
    1521: "Oracle",
    2049: "NFS",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    5900: "VNC",
    6379: "Redis",
    8080: "HTTP-Alt",
    8443: "HTTPS-Alt",
    27017: "MongoDB"
}

for port in common_ports:
    resultt = port_scanner("127.0.0.1",port)
    if resultt == f"port {port} is open":
        print(f"port {port}:{common_ports[port]} is open")
    else:
        print(f"port {port} is closed")




