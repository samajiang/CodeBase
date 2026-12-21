"""
推导式写法
"""
#生成1到10的整数
# my_generator = (i for i in range(1, 11))
# print(my_generator)
# print(type(my_generator))

# #生成1到10的偶数
# my_generator2 = (i for i in range(1,11) if i % 2 ==0)
#
# #从生成器获取数据
# print(next(my_generator))
# print(next(my_generator))
# print(next(my_generator2))
# print(next(my_generator2))
#
# #验证生成器与列表所占用的内存
# import sys
# my_list = [i for i in range(1, 10000000)]
# my_generator3 = [(i for i in range(1, 10000000))]
# print(sys.getsizeof(my_generator3))
# print(sys.getsizeof(my_list))

"""
yield写法
"""
#生成1到10的整数
def my_generator4():
    for i in range(1, 11):
        #yield做了三件事：1.创建生成器；2.把值存储在生成器中；3.返回生成器
        yield i

mg = my_generator4()
print(next(mg))
print(next(mg))
print(next(mg))
