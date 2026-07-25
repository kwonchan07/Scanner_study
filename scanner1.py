import socket

# 포트 스캔 함수
def scan_ports(host, ports):

    # socket 생성
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # 타임아웃 설정
    sock.settimeout(1)

    # host, ports로 소켓에 연결한 값을 변수에 저장
    result = sock.connect_ex((host, ports))

    # 소켓 닫기
    sock.close()

    # 소켓이 열려있으면 T 아니면 F
    if result == 0:
        return True
    else:
        return False

# 도메인, 포트 범위 입력 밑 split으로 구별
host = input("도메인: ")
port_range = input("포트 범위: ").split('-')
start_p = int(port_range[0])
end_p = int(port_range[1])

print("도메인: ", host)
print("포트 범위: ", start_p, "-", end_p)

# 열린 포트 수를 셀 변수
count = 0

# 포트를 돌면서 열렸으면 출력 및 변수에 +1 , 닫혔으면 출력만
for port in range(start_p, end_p + 1):
    scan_open = scan_ports(host, port)

    if scan_open:
        print("포트:", port, "OPEN")
        count += 1
    else:
        print("포트:", port, "CLOSED")

# 몇개가 열려 있는지 확인 및 출력
print("Scan complete.", count, "open port found.")
