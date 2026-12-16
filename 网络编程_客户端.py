import socket
#客户端
clent = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
clent.connect(('172.27.224.1', 10082))
print(clent.recv(1024).decode("utf-8"))
clent.send(b"hello,nihao")
