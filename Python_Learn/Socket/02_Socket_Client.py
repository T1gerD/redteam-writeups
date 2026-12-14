import socket

socket_client = socket.socket()
socket_client.connect(("localhost", 8888))

while True:
    msg = input("请输入要给服务端发送的消息：").encode("utf-8")
    if msg.decode("utf-8").strip() == "exit":
        break
    socket_client.send(msg)
    recv_data = socket_client.recv(1024).decode("utf-8").strip()
    print(f"服务端回复的消息是：{recv_data}")

socket_client.close()