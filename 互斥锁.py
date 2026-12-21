import threading

g_num = 0

#创建线程锁
lock = threading.Lock()


def fun1():
    #加锁
    lock.acquire()
    global g_num
    for i in range(1000000):
        g_num += 1
    print(g_num)
    print("-"*23)
    #释放锁
    lock.release()


def fun2():
    #加锁
    lock.acquire()
    global g_num
    for i in range(1000000):
        g_num += 1
    print(g_num)
    lock.release()


def fun3():
    with lock:
        global g_num
        for i in range(1000000):
            g_num += 1
    print(g_num)
    print("-" * 23)

if __name__ == '__main__':
    t1 = threading.Thread(target=fun1)
    t2 = threading.Thread(target=fun2)
    t1.start()
    t2.start()