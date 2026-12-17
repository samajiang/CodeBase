"""
实现边打代码边听歌
1，导包
2，创建进程对象
3，关联函数
4，启动进程
进程传参的两个方式
1，args：接受所有的位置参数
2，kwargs：接受所有的关键字参数
"""
import multiprocessing

def coding(name,num):
    for i in range(1,num+1):
        print(f"{name}在敲第{i}代码")

def music(name,count):
    for i in range(1,count+1):
        print(f"{name}在听第{i}首歌")


if __name__ == '__main__':
    p1 = multiprocessing.Process(target=coding,args=("ldd",999))
    p2 = multiprocessing.Process(target=music,kwargs={'name':"ggbond",'count':999})
    p1.start()
    p2.start()