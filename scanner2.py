import argparse
import socket
import threading
import time

# 서비스 이름을 알아볼 함수
def get_service_name(port):
    
    # tcp 포트로 서비스 이름을 찾은 후 저장 없으면 "Unknown"을 반환
    try:
        name = socket.getservbyport(port, "tcp")
        return name
    except OSError:
        return "Unknown"

# 스캐너 함수
def scan_ports(host, port, open_ports):
    # 소켓 생성 및 타임아웃 설정
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    # host, port로 연결한 소켓의 값을 저장
    result = sock.connect_ex((host, port))

    # 값이 0이면 열린 포트 리스트에 추가
    if result == 0:
        open_ports.append(port)
    
    #소켓 닫기
    sock.close()

# parser 변수에 argparse 라이브러리에 있는 ArgumentParser() 함수를 통해 호스트, 포트, 스레드 값을 옵션으로 추가
parser = argparse.ArgumentParser()
parser.add_argument("--host", required=True)
parser.add_argument("--ports", required=True)
parser.add_argument("--threads", type=int, default=50) # 스레드의 값을 정수형으로 저장하고 입력이 안되면 기본값을 50으로 고정
args = parser.parse_args() # 옵션들을 하나의 변수에 저장

#변수로 따로 저장하여 사용하기 편하게 함
host = args.host
thread_limit = args.threads

# 포트 범위를 "-"로 구별하여 앞포트, 뒷포트로 나누어 저장
parts = args.ports.split('-')
start_p = int(parts[0])
end_p = int(parts[1])

# 입력 받은 값들을 다시 출력하면서 확인 시키기
print("Scanning", host, "(ports " + str(start_p) + "-" + str(end_p) + ")", "with", thread_limit, "threads...")

# 시작 시간, 열린 포트 리스트, 실행 중인 스레드 리스트 생성
start_time = time.time()
open_ports = []
running_threads = []

# 포트를 돌면서 스레드 생성 및 리스트에 추가
for port in range(start_p, end_p + 1):
    t = threading.Thread(target=scan_ports, args=(host, port, open_ports))
    t.start()
    running_threads.append(t)

    # 스레드 제한을 만든 후 다 끝날때까지 멈췄다가 다시 실행
    if len(running_threads) >= thread_limit:
        for rt in running_threads:
            rt.join()
        running_threads = []

for rt in running_threads:
    rt.join()

# 열린 포트 리스트를 정렬
open_ports.sort()

# 포트 리스트를 돌면서 열린 포스트를 서비스 이름에서 찾아서 어떤 서비스가 열려 있는지 출력
for port in open_ports:
    service_name = get_service_name(port)
    print("Port", port, "(" + service_name + ")", ": OPEN")
    
# 끝난 시간, 걸린 시간, 닫힌 포트 개수를 변수에 저장
end_time = time.time()
elapsed_time = end_time - start_time
closed_count = (end_p - start_p + 1) - len(open_ports)

# 결과값 출력
print("Scan finished in " + str(round(elapsed_time, 1)) + "s", "(open:", len(open_ports), ", closed:", closed_count, ")")
