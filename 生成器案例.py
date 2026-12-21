""""
使用生成器将txt文件里的内容分批读取
"""
import math


#定义函数，接收每批次的歌词条数，返回一个生成器
def read_file(batch_size):
    """
    自定义的歌词批量分词器
    :param batch_size: 每批次的歌词条数
    :return: 生成器，每个元素一批数据，例如：（8条，8条，8条）
    """
    #打开文件
    with open('./data/ghdjkawjd.txt','r',encoding='utf-8') as f:
        #一次读取所有行
        lines = f.readlines()
        #计算批次总数假设5批
        batch_num =math.ceil(len(lines)/batch_size)#向上取整
        #for循环，生成每批次的歌词，放到生成器里并返回
        for idx in range(batch_num):
            #第一批歌词，idx = 0，歌词为第一条到第八条，索引0到7
            # 第二批歌词，idx = 1，歌词为第九条到第十八条，索引8到17
            #idx*batch_size表示每批次的起始行号，(idx+1)*batch_size表示每批次的结束行号
            yield lines[idx*batch_size:(idx+1)*batch_size]#生成器，每批次8条歌词,idx就是0，1，2，3，4


dc = read_file(8)
print(next(dc))
