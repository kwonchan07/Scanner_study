import argparse
import socket
import threading
import time

def get_service_name(port):
    try:
        name = socket.getservbyport(port, "tcp")
        return name
    except OSError:
        return "Unknown"

def scan_ports(host, port, open_ports):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    result = sock.connect_ex((host, port))

    if result == 0:
        open_ports.append(port)
    
    sock.close()

parser = argparse.ArgumentParser()
parser.add_argument("--host", required=True)
parser.add_argument("--ports", required=True)
parser.add_argument("--threads", type=int, default=50)
args = parser.parse_args()

host = args.host
thread_limit = args.threads

parts = args.ports.split('-')
start_p = int(parts[0])
end_p = int(parts[1])

print("Scanning", host, "(ports " + str(start_p) + "-" + str(end_p) + ")", "with", thread_limit, "threads...")

start_time = time.time()
open_ports = []
running_threads = []

for port in range(start_p, end_p + 1):
    t = threading.Thread(target=scan_ports, args=(host, port, open_ports))
    t.start()
    running_threads.append(t)

    if len(running_threads) >= thread_limit:
        for rt in running_threads:
            rt.join()
        running_threads = []

for rt in running_threads:
    rt.join()

open_ports.sort()

for port in open_ports:
    service_name = get_service_name(port)
    print("Port", port, "(" + service_name + ")", ": OPEN")

end_time = time.time()
elapsed_time = end_time - start_time
closed_count = (end_p - start_p + 1) - len(open_ports)

print("Scan finished in " + str(round(elapsed_time, 1)) + "s", "(open:", len(open_ports), ", closed:", closed_count, ")")
