import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('172.27.224.1', 10082))
client.send('Hello World'.encode('utf-8'))
path = r"D:\image.png"
with open(path,"rb") as f:
    #循环读取内容
    while True:
        data = f.read(8192)
        if len(data)==0:
            break
        client.send(data)

client.close()
