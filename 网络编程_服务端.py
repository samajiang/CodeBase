import socket
#服务端
#第一个参数是指定使用IPV4还是IPV6，默认AF_INET(ipv4)
#第二个参数是指定使用UDP还是TCP协议，默认SOCK_STREAM(TCP)
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(('172.27.224.1', 10082))
s.listen(5)
#设置端口号重用
s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,True)
client_socket,client_info = s.accept()
client_socket.send(b"welcome")#b是指将后边的对象转为二进制
print(client_info,client_socket.recv(1024).decode("utf-8"))#decode指解码
s.close()


