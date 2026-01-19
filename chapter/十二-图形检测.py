import cv2
import numpy as np





'''Canny边缘检测'''
# Canny算法根据像素的梯度变化查找图像的边缘（多级边缘检测），最终可以绘制出十分精细的二值边缘图像
edges = cv2.Canny(img, threshold1, threshold2, apertureSize, L2gradient)
# img：检测的原始图像
# threshold1：计算过程中使用到的第一个阈值。可以是最小阈值，也可以是最大阈值。通常用来设置最小阈值
# threshold2：计算过程中使用到的第一个阈值。通常用来设置最大阈值
# apertureSize：可选，Sobel算子的孔径大小
# L2gradient：可选，计算图像梯度的标识，默认值为False。值为True时，会采用更精准的算法进行计算
# edges：计算后得出的边缘图像，是一个二值灰度图像

# 通过调整两个阈值来控制检测的精细程度。都较小时，会检测出较多的边缘；都较大时，会忽略较少的边缘

# Canny边缘检测受图像中的噪声影响很大，务必先去除图像中的噪声





'''霍夫变换'''
# 霍夫变换是一种特征检测，能够判断图像中的特殊形状

'''直线检测'''
# 霍夫直线变换是通过霍夫坐标系的直线与笛卡尔坐标系的点之间的映射关系来判断是否构成直线
cv2.HoughLines()    # 用于检测无限延长的直线
cv2.HoughLinesP()   # 用于检测线段。只能检测二值灰度图像，会把找出的所有线段的两个端点坐标保存成一个数组

lines = cv2.HoughLinesP(image, rho, theta, threshold, minLineLength, maxLineGap)
# image：检测的原始图像
# rho：检测直线使用的半径步长，值为一时，表示检测所有可能的半径步长
# theta：搜索直线的角度，值为 Pi/180 时，表示检测所有角度
# threshold：阈值，该值越小，检测出的直线就越多
# minLineLength：线段的最小长度，小于该长度的直线不会被记录
# maxLineGap：线段之间的最小距离
# lines：一个二维数组，每一条线段也是一个数组，格式为[[x1,y1,x2,y2], [x1,y1,x2,y2]···]



'''圆环检测'''
使用该方法前应该为原始图像进行降噪处理，否则会影响检测结果
circles = cv2.HoughCircles(image, method, dp, minDist, param1, param2, minRadius, maxRadius)
# image：检测的原始图像
# method：检测方法， 4.0及以前版本仅提供cv2.HOUGH_GRANDIENT
# dp：累加器分辨率与原始图像分辨率之比的倒数。原始图像与累加器的分辨率之比
# minDist: 圆心之间的最小距离
# param1: 可选，Canny边缘检测使用的最大阈值
# param2: 检测圆环结果的投票数，值越大，检测的圆环越少，但越精确
# minRadius: 圆的最小半径
# maxRadius: 圆的最大半径
# circles： 一个二维数组，每个数组包含了圆心的横纵坐标和半径


