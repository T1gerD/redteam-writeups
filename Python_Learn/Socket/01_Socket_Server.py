import socket

socket_server = socket.socket()
socket_server.bind(("localhost", 8888))
socket_server.listen(1)

conn, addr = socket_server.accept()

print(f"接收到了客户端的信息，客户端的信息是：{addr}")

while True:
    data = conn.recv(1024).decode("utf-8")
    if data.strip() == "exit":
        break
    print(f"客户端发来的消息是：{data.strip()}")
    msg = (input("请输入你要和客户端回复的消息：") + '\n').encode("utf-8")
    if msg.decode().strip() == "exit":
        break
    conn.send(msg)

conn.close()
socket_server.close()