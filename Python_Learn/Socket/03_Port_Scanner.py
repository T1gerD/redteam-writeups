import socket
import argparse
import concurrent.futures

def scan_port(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    result = s.connect_ex((ip, port))
    banner = "无"
    if result == 0:
        s.settimeout(1.0)
        try:
            banner_bytes = s.recv(1024)
            if not banner_bytes:
                banner = "未知服务（无Banner返回）"
            else:
                banner = banner_bytes.decode("utf-8").strip()
        except socket.timeout:
            banner = "未知服务（接收Banner超时）"
    s.close()
    return port, result == 0, banner

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("-i", "--ip", required=True)
    parser.add_argument("-p", "--port", required=True)
    args = parser.parse_args()

    target_ip = args.ip
    try:
        start_port, end_port = map(int, args.port.split("-"))
    except Exception as e:
        start_port = end_port = int(args.port)
    open_ports = []
    if start_port < end_port:
        print(f"🚀 开始扫描{target_ip}的{start_port}到{end_port}端口...")
    else:
        print(f"🚀 开始扫描{target_ip}的{start_port}端口...")
    print(f"{'端口':^6}|{'状态':^8}| {'Banner/服务标识'}")
    print("-" * 50)
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
        future_list = []
        for current_port in range(start_port, end_port + 1):
            future = executor.submit(scan_port, target_ip, current_port)
            future_list.append(future)
        for future in concurrent.futures.as_completed(future_list):
            port_num, is_open, service_banner = future.result()
            opn = "open" if is_open else "closed"
            results.append([port_num, opn, service_banner])
            if is_open:
                open_ports.append(port_num)

        results.sort(key=lambda x: x[0])
        for result in results:
            print(f"{result[0]:^8}|{result[1]:^10}| {str(result[2])}")

    open_ports.sort()
    if start_port < end_port:
        if open_ports:
            print("\n📊 扫描统计")
            print(f"共发现 {len(open_ports)} 个开放端口。")
            print(f"列表如下：{open_ports}")
        else:
            print(f"未发现开放端口")

        # filename = "open_port.txt"
        # with open(filename, "w", encoding="utf-8") as f:
        #     for port in open_ports:
        #         f.write(f"目标 IP：{target_ip}\n")
        #         f.write(f"扫描范围：{start_port}-{end_port}\n")
        #         f.write("-"*20 + "\n")
        #         for p in open_ports:
        #             f.write(f"端口 {p} 开放\n")
        #     print(f"\n🎉 扫描结束！结果已保存至{filename}")