import socket, sys

def scan(host, start, end):
    print(f"扫描 {host} 端口 {start}-{end}")
    for port in range(start, end + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        try:
            s.connect((host, port))
            print(f"[+] {port} 开放")
        except:
            pass
        finally:
            s.close()

if __name__ == "__main__":
    host = sys.argv[1]
    start = int(sys.argv[2])
    end = int(sys.argv[3])
    scan(host, start, end)
