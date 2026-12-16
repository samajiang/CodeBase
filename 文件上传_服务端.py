"""
1,创建socket对象
2，绑定ip和端口号
3，设置最大监听数
4，等待客户端申请连接
5，读取客户端上传的文件数据
6，把读取到的数据放到指定文件夹中
7释放资源
"""
import socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('172.27.224.1', 10082))
server.listen(5)
client_socket,client_info = server.accept()
print(client_socket.recv(8192).decode("utf-8"))
with open("./data/mydata.png", 'wb') as f:
    #循环读取数据
    while True:
        data = client_socket.recv(8192)
        if len(data) ==0:
            break
        f.write(data)

server.close()
