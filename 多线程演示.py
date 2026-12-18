"""
线程也是会抢资源的，抢的是进程抢过来的资源
线程直接的数据是共享的，定义一个全局变量同一个进程里的所有线程都可以读取访问
"""
import threading
import time
mylist = []

def coding():
    for i in range(1,999):
        print(f"我在打第{i}段代码")

def music():
    for i in range(1,999):
        print(f"我在听第{i}首歌")


def in_list():
    for i in range(1,10):
        print(f"写入数据{i}")
        mylist.append(i)

def re_list():
    for i in mylist:
        print(f"读取{i}")

if __name__ == '__main__':

    t1 = threading.Thread(target=in_list())
    t2 = threading.Thread(target=re_list())
    t1.start()
    time.sleep(2)
    t2.start()
    # t1 = threading.Thread(target=coding)
    # t2 = threading.Thread(target=music)
    # t1.start()
    # t2.start()
