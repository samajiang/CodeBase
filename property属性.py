"""
property属性
property属性，也称为属性方法，是Python中一种特殊的方法，用于将类的方法转换为属性。
"""


# #装饰器用法示例
# #@property,修饰器，将方法转换为属性
# #@获取值的函数名.setter,修饰器，将方法转换为属性的赋值方法
#
# #定义学生类，，私有属性age，通过peoperty简化调用
# class Student:
#     def __init__(self):
#         self.__age = 18
#
#     @property
#     #获取age的值
#     def age(self):
#         return self.__age
#
#     @age.setter
#     #设置age的值
#     def age(self,age):
#         self.__age = age
#
#
# if __name__ == '__main__':
#     student = Student()
#     #这样别人看的时候就分不清是调用方法还是属性了，因为age既可以调用也可以赋值
#     student.age = 98
#     print(student.age)


#类属性方法用法示例
class Student:
    def __init__(self):
        self.__age = 18

    def fetch_age(self):
        return self.__age

    def set_age(self,age):
        self.__age = age

    age = property(fetch_age,set_age)


if __name__ == '__main__':
    student = Student()
    print(student.age)
    student.age = 98
    print(student.age)
