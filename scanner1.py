import socket

def scan_ports(host, ports):

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    result = sock.connect_ex((host, ports))
    
    sock.close()

    if result == 0:
        return True
    else:
        return False

host = input("도메인: ")
port_range = input("포트 범위: ").split('-')
start_p = int(port_range[0])
end_p = int(port_range[1])

print("도메인: ", host)
print("포트 범위: ", start_p, "-", end_p)

count = 0

for port in range(start_p, end_p + 1):
    scan_open = scan_ports(host, port)

    if scan_open:
        print("포트:", port, "OPEN")
        count += 1
    else:
        print("포트:", port, "CLOSED")

print("Scan complete.", count, "open port found.")
