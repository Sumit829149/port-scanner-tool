import socket
import ipaddress


def check_ip(ip):
    try:
        address = ipaddress.ip_address(ip)
        if address.version == 4:
            return 4
        else:
            return 6
    except ValueError:
        return None


def scan_ports(ip, start_port, end_port):

    open_ports = []

    version = check_ip(ip)

    if version is None:
        print("Invalid IP Address")
        open_ports.append({
            "port": "-",
            "service": "Invalid IP Address"
        })
        return open_ports

    if version == 4:
        family = socket.AF_INET
    else:
        family = socket.AF_INET6

    print(f"Scanning IPv{version} address {ip}")
    print(f"Port Range : {start_port} - {end_port}")

    for port in range(start_port, end_port + 1):

        sock = socket.socket(family, socket.SOCK_STREAM)
        sock.settimeout(0.2)

        try:
            result = sock.connect_ex((ip, port))

            if result == 0:

                try:
                    service = socket.getservbyport(port)
                except OSError:
                    service = "Unknown"

                print(f"Port {port} is Open ({service})")

                open_ports.append({
                    "port": port,
                    "service": service
                })

        except socket.error as err:
            print(f"Error on port {port}: {err}")

        finally:
            sock.close()

    print(f"\nTotal Open Ports : {len(open_ports)}")

    return open_ports