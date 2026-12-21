"""
自定义的类，只要实现了__iter__()和__next__()方法，就是一个迭代器
目的：
隐藏底层的实现细节，只暴露接口给用户，用户只需要调用接口即可
惰性加载，按需加载，节省内存
"""
#模拟rang(1,6)自定义一个迭代器实现同等逻辑
# for i in range(1,6):
#     print(i)
# print("-"*23)

#自定义迭代器类
class MyRange():
    #初始化方法,指定起始位置和结束位置
    def __init__(self, start, end):
        self.current_value = start #当前值,默认为开始值
        self.end = end

    #重写__iter__()方法,返回迭代器对象
    def __iter__(self):
        return self

    #重写__next__()方法,返回下一个值
    def __next__(self):
     #判断当前值是否小于结束值
        if self.current_value >= self.end:
            #抛出StopIteration异常,表示迭代结束
           raise StopIteration
        else:
            #返回当前值
            current_value = self.current_value
            self.current_value += 1
            return current_value

#使用自定义迭代器类
my_range = MyRange(1, 6)
# for i in my_range:
#     print(i)
print(next(my_range))
print(next(my_range))
