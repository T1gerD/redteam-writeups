import socket
import argparse
import concurrent.futures

def scan_port(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # 选择IPv4，TCP连接方式
    s.settimeout(0.5)  # 无返回结果时等待0.5秒
    result = s.connect_ex((ip, port))
    banner = ""
    if result == 0:  # 判断是否开放
        s.settimeout(1.0)  # 等待Banner返回
        try:
            banner_bytes = s.recv(1024)  # 接收Banner
            if not banner_bytes:  # 没接收到Banner时
                banner = "未知服务（无Banner返回）"
            else:
                banner = banner_bytes.decode("utf-8").strip()  # 将Banner解码
        except socket.timeout:
            banner = "未知服务（接收Banner超时）"
    s.close()  # 关闭连接
    return port, result == 0, banner  # 返回端口号、是否开放、Banner

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("-i", "--ip", required=True)  # 命令行IP参数
    parser.add_argument("-p", "--port", required=True)  # 命令行端口参数
    args = parser.parse_args()  # 接收命令行中的所有参数

    target_ip = args.ip  # 将IP参数的值赋给变量
    # 判断端口参数是范围还是单个端口
    try:
        start_port, end_port = map(int, args.port.split("-"))  # 是范围就剪切并接收
    except Exception as e:
        start_port = end_port = int(args.port)  # 是单个端口就直接接收
    open_ports = []  # 初始化一个列表在扫描多端口时用来记录开放端口
    if start_port < end_port:  # 判断是否为多端口
        print(f"🚀 开始扫描{target_ip}的{start_port}到{end_port}端口...")
    else:
        print(f"🚀 开始扫描{target_ip}的{start_port}端口...")
    print(f"{'端口':^6}|{'状态':^8}| {'Banner/服务标识'}")  # 以表格的形式打出
    print("-" * 50)
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:  # 多线程扫描
        future_list = []
        for current_port in range(start_port, end_port + 1):
            future = executor.submit(scan_port, target_ip, current_port)  # 启动扫描
            future_list.append(future)
        for future in concurrent.futures.as_completed(future_list):  # 将完成的任务拿出来并获取返回值
            port_num, is_open, service_banner = future.result()
            opn = "open" if is_open else "closed"
            results.append([port_num, opn, service_banner])  # 将信息放入列表
            if is_open:
                open_ports.append(port_num)  # 将开放端口记录

        results.sort(key=lambda x: x[0])  # 以端口号排序
        for result in results:  # 打印出信息
            print(f"{result[0]:^8}|{result[1]:^10}| {str(result[2])}")

    open_ports.sort()
    if start_port < end_port:  # 判断是否为多端口扫描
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