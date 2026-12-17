"""
实现边打代码边听歌
1，导包
2，创建进程对象
3，关联函数
4，启动进程
进程传参的两个方式
1，args：接受所有的位置参数
2，kwargs：接受所有的关键字参数
********************************************
查看当前进程的pid
用os：
os.getpid()
用multiprocessing：
multiprocessing.current_process().pid

查看当前进程的父进程pid
用os：
os.getppid()
在main中创建的进程如果没有特殊指定，他们的父进程都是mian
mian的父进程就是pycharm这个软件的进程
"""
import multiprocessing
import os

def coding(name,num):
    for i in range(1,num+1):
        print(f"{name}在敲第{i}代码")

def music(name,count):
    for i in range(1,count+1):
        print(f"{name}在听第{i}首歌")


if __name__ == '__main__':
    p1 = multiprocessing.Process(target=coding,args=("ldd",999))
    p2 = multiprocessing.Process(target=music,kwargs={'name':"ggbond",'count':999})
    #开启进程守护，在主进程停止的情况下，子进程同步销毁，不需要主进程等待子进程
    p1.daemon = True
    p1.start()
    p2.start()
    print(os.getpid())
    print(multiprocessing.current_process().pid)