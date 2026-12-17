"""
实现边打代码边听歌
1，导包
2，创建进程对象
3，关联函数
4，启动进程
"""
import multiprocessing

def coding():
    for i in range(1,999999999999999):
        print(f"我在敲第{i}代码")

def music():
    for i in range(1,999999999999999):
        print(f"我在听第{i}首歌")



if __name__ == '__main__':
    #p1关联了coding函数，p2关联了music函数，谁抢到cpu资源谁就执行
    p1 = multiprocessing.Process(target=coding)
    p2 = multiprocessing.Process(target=music)

    p1.start()
    p2.start()