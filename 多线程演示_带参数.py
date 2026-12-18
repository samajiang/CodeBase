"""
线程也是会抢资源的，抢的是进程抢过来的资源
"""
import threading

def coding(name,num):
    for i in range(1,num+1):
        print(f"{name}在打第{i}段代码")

def music(name,count):
    for i in range(1,count+1):
        print(f"{name}在听第{i}首歌")


if __name__ == '__main__':
    t1 = threading.Thread(target=coding,args=("ldd",99))
    t2 = threading.Thread(target=music,kwargs={'name':"chen",'count':99})
    t1.start()
    t2.start()