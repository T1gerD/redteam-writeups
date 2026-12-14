import socket
from urllib import request

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("www.baidu.com", 80))

request = "GET / HTTP/1.1\r\nHost: www.baidu.com\r\nConnection: close\r\n\r\n"

client.send(request.encode("utf-8"))

response = b""

while True:
    data = client.recv(4096)
    if not data:
        break
    response += data

client.close()

print(response.decode("utf-8"))