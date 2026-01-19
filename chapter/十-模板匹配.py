import cv2
import numpy as np
import os
import sys




'''1. 模板匹配方法'''

# 模板是被查找的图像
# 模板匹配是指查找模板在原始图像中的哪个位置的过程（本质也是逐个对比）

result = cv2.matchTemplate(image, templ, methed, mask)
# image:原始图像
# templ: 模板图像 (尺寸不能大于原始图像)
# method: 匹配的方法，笔记详见图片及其markdown形式
# mask: 掩模，可选，只有cv2.TM_SQDIFF 和 cv2.TM_CCORR_NORMED这两种支持可选
# result: 计算得出的匹配结果， 详解问AI后再做笔记 （每个匹配的结果储存在模板左上角对应的像素点的索引位置）
# 所以最终返回的是一个 W-w+1列，H-h+1行的32位浮点型数组




'''单模板匹配'''
# 只用到一个模板的场景。在此基础上：
# 单目标匹配：仅获取匹配程度最高的一个结果
# 多目标匹配：同时获取所有匹配结果较高的结果


    '''单目标匹配'''
# 含义：仅获取匹配程度最高的一个结果

# 解析二维数组中的最大值、最小值以及这两个值对应的坐标
minValue, maxValue, minLoc, maxLoc = cv2.minMaxLoc(src, mask)
# scr:matchTemplate()方法计算得到的数组
# mask:掩模，可选
# minValue：数组中的最小值。minLoc：最小值的坐标，格式为（x，y）。（平方差匹配适用）
# maxValue：数组中的最大值。maxLoc：最大值的坐标，格式为（x，y）。（相关匹配或者相关系数适用）



# 实例：查找重复的图像（格式与分辨率大小可能不相同，但内容相同）

PIC_PATH = ''                       # 图像文件夹地址
width, height = 100, 100            # 缩放比例
pic_file = os.listdir(PIC_PATH)     # 所有图像文件列表
same_pic_index = []                 # 相同图像的索引列表
imgs = []                           # 缩放后的图像对象列表
has_same = set()                    # 相同图像的集合
count = len(pic_file)               # 图像数量

if count == 0:                      # 如果图像数量为零
    print('没有图像')
    sys.exit(0)                     # 停止程序

for file_mane in pic_file:          # 遍历图像文件
    pic_name = PIC_PATH + file_name # 拼接完整文件名
    img = cv2.imread(pic_name)      # 创建文件的图像
    img = cv2.resize(img, (width, height))      # 缩放成统一大小
    imgs.append(img)                # 按文件顺序保存图像对象

for i in range(0, count - 1):       # 遍历所有图像文件，不遍历最后一个图像
    if i in has_same:               # 如果此图像已经找到相同的图像
        continue                    # 跳过
    templ = imgs[i]                 # 取出模板图像
    same = [i]                      # 与templ内容相同的图像的索引列表
    for j in range(0+i+1, count)    # 从templ的下一位置开始遍历
        if j in has_same:           # 如果此图像已经找到相同的图像
            continue                # 跳过
        pic = imgs[j]               # 取出对照图像
        #  比较两幅图像的相似度
        results = cv2.matchTemplate(pic, templ, cv2.TM_CCOEFF_NORMED)
        if results > 0.9:           # 如果相似度大于90%， 认为是同一幅图像
            same.append(j)          # 记录对照图像的索引
            has_same.add(i)         # 模板图像已找到相同图像
            has_same.add(j)         # 对照图像已找到相同的图像
    if len(same) > 1:               # 如果模板图像找到了至少一幅与自己相同的图像
        same_pic_index.append(same) # 记录相同图像的索引
        
for same_list in same_pic_index:    # 遍历所有相同图像的索引
    text = "相同的照片："
    for same in same_list:
        text += str(pic_file[same]) + ','   # 拼接文件名
    print(text)





    '''多目标匹配'''
# 一般使用相关匹配或者相关系数匹配，再设置一阈值，若大于则认为相同


# 实例：为所有匹配结果绘制红框
# tips：数组的列数在图像坐标系中为横坐标，行数为纵坐标

img = cv2.imread('background2.jpg')         # 读取原始图像
templ = cv2.imread('template.png')          # 读取模板图像
height, width, c = templ.shape              # 获取模板图像的高度，宽度和通道数
results = cv2.matchTemplate(img, templ, cv2.TM_CCOEFF_NORMED)       # 按照标准相关系数匹配
for y in range(len(results)):
    for x in range(len(results[y])):
        if results[y][x] > 0.99             # 设0.99为阈值
            # 匹配结果处绘制红色矩形框
            cv2.rectangle(img, (x, y), (x + width, y + height), (0, 0, 255), 2)
cv2.imshow('aim', img)
cv2.waitKey()
cv2.destroyAllWindows()





'''多模板匹配'''
# 同时查找多个模板。实际上是进行了n次“单模板多目标匹配”操作

# 实例：同时匹配3个不同的模板

# 自定义方法：获取模板匹配成功后所有红框的坐标
def myMatchTemplate(img, templ):
    height, width, c = templ.shape              # 获取模板图像的高度，宽度和通道数
    # 按照标准相关系数匹配
    results = cv2.matchTemplate(img, templ, cv2.TM_CCOEFF_NORMED)
    loc = list()                                # 红框的坐标列表
    for i in range(len(results)):               # 遍历行（纵坐标）
        for j in range(results[i]):             # 遍历列（横坐标）
            if results[i][j] > 0.95:            # 若相关系数大于0.95则认为匹配成功
                # 添加红框对角线两点坐标
                loc.append((j, i, j + width, i + height))
    return loc

img = cv2.imread("background2.jpg")
templs = list()                                 # 创建模板列表
templs.append(cv2.imread("template.png"))
templs.append(cv2.imread("template2.png"))
templs.append(cv2.imread("template3.png"))

loc = list()
for t in templs:
    loc += myMatchTemplate(img, t)

for i in loc:
    cv2.rectangle(img, (i[0], i[1]), (i[2], i[3]), (0, 0, 255), 2)

cv2.imshow('img', img)
cv2.waitKey()
cv2.destroyAllWindows()
