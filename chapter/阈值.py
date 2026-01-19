import cv2
import numpy as np


'''阈值简述'''
# 阈值就是图像处理中与每一个像素比较大小后根据结果进行不同处理的基准值






'''阈值处理函数'''
retval, dst = cv2.threshold(src, thresh, maxval, type)
# retval：处理时所采用的阈值
# dst: 经过阈值处理后的图像
# scr:被处理的原图像
# thresh：阈值
# maxval:处理过程中采用的最大值
# type:阈值处理类型





'''二值化处理'''
# 将灰度图像处理为非黑即白，使得轮廓分明，对比明显 （当然逻辑范式满足即可，只是一般使用灰度图像，彩色图像就会导致颜色夸张化）

# 逻辑范式：
''' if 像素值 <= 阈值：像素值 = 0
    else：像素值 = 最大值（maxval）  '''

# type参数改为 cv2.THRESH_BINARY 即可



'''反二值化处理'''

# 逻辑范式
''' if 像素值 <= 阈值：像素值 = 最大值
    else： 像素值 = 0  '''

# type参数改为 cv2.THRESH_BINARY_INV 即可



'''零处理'''
# 零处理就是将一个阈值范围内的像素处理为零，而范围之外的像素值保持不变



# 低于阈值零处理

# 逻辑范式
''' if 像素值 <= 阈值：像素值 = 0
    else： 像素值 = 原值  '''

# type参数改为 cv2.THRESH_TOZERO
# 彩色图像会使得深颜色区域变得更深


# 超出阈值零处理

# 逻辑范式
''' if 像素值 <= 阈值： 像素值 = 原值
    else：像素值 = 0  '''

# type参数改为 cv2.THRESH_TOZERO_INV 即可
# 彩色图像会使得浅颜色区域的颜色分量取相反的极值





'''截断处理'''

# 逻辑范式
''' if 像素值 <= 阈值： 像素值 = 原值
    else： 像素值 = 阈值'''

# type参数改为 cv2.THRESH_TRUNC 即可
# 彩色图像会使得 亮度有所降低， 还会使浅颜色区域的颜色更浅





''' 自适应处理 '''
# 需要解决的问题：很多时候，图像的色彩是不均衡的，不能只使用一种阈值处理 （一般而言，截断处理的效果是最好的）
# 自适应处理：图像中的不同区域使用不同的阈值。阈值由图中不同正方形区域按指定算法计算得出。

img = cv2.adaptiveThreshold(src, maxValue, adaptiveMethod, thresholdType, blockSize, c)

# img: 经过阈值处理返回的图像
# src: 被处理的图像， 但仅支持灰度图像  （最终效果呈现素描风）
# maxValue: 阈值处理采用的最大值
# adaptiveMethod: 自适应阈值的计算方法
# thresholdType: 阈值处理类型， 只能是 cv2.THRESH_BINARY 或 cv2.THRESH_BINARY_INV
# blockSize: 正方形区域的边长（当然是整数型）
# c: 常量，最终的阈值等于 算法计算值 - c   （是"减"）

# - 计算算法：
# - cv2.ADAPTIVE_THRESH_MEAN_C: 对正方形区域内的所有像素值进行平均加权
# - cv2.ADAPTIVE_THRESH_GAUSSIAN_C: 根据高斯函数按中心点距离进行加权计算





'''Otsu 方法'''
# 能够遍历所有可能的阈值，从中找到最合适的阈值

# 实现：type参数多传一个cv2.THRESH_OTSU , 且把thresh设为0， 依然只能对灰度图像使用




'''阈值处理的应用 - 阈值调试器'''
# 核心就是勾勒轮廓特征

# 滑动条
cv2.createTrackbar(trackbarName, winname, value, count, onChange)
# trackbarName: 滑动条的名称
# winname: 显示滑动条的窗口名称
# value: 滑动条的初始值
# count: 滑动条的最大值
# onChange: 一个回调函数（将滑动条要实现的操作封装在这个函数）

# 获取滑动条上的值
retval = cv2.getTrackbarPos(trackbarname, winname)


# 阈值调试器
import cv2


img = cv2.imread("car.jpg")
def show(trackbarname, type):
	gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
	# 获取滑动条的阈值
	t = cv2.getTrackbarPos(trackbarname, 'Trackbar')
	# 进行阈值处理
    _, dst = cv2.threshold(gray, t, 255, type)
    cv2.imshow('TrackBar', dst)

def change():
    show("BINARY", cv2.THRESH_BINARY)


def change2():
    show("BINARY_INV", cv2.THRESH_BINARY_INV)


cv2.namedWindow("TrackBar")
cv2.resizeWindow("TrackBar", 640, 340)
cv2.createTrackbar("BINARY", "TrackBar", 127, 255, change)
cv2.createTrackbar("BINARY_INV", "TrackBar", 127, 255, change2)
show("BINARY", cv2.THRESH_BINARY)
cv2.waitKey()
cv2.destroyAllWindows()


