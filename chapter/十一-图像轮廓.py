import cv2
import numpy as np





'''查找轮廓'''


# cv2.findContours() 通过计算图像梯度来判断边缘然后将边缘的点封装为数组返回
contours, hierarchy = cv2.findContours(img, mode, method)
# img：即被检测的图像。必须是8位单通道二值图像。（比如原始图像是彩色图像，必须转为灰度图像，并经过二值化阈值处理）
# mode：轮廓的检索模式
    # cv2.RETR_EXTERNAL：只检测外轮廓
    # cv2.RETR_LIST：检测所有轮廓，但不建立层次关系
    # cv2.RETR_CCOMP：检测所有轮廓，并建立两级层次关系
    # cv2.RETR_TREE：检测所有轮廓，并建立树状结构的层次

# method：检测轮廓时使用的方法
    # cv2.CHAIN_APPROX_NODE : 储存轮廓上的所有点
    # cv2.CHAIN_APPEOX_SIMPLE : 只保存水平、垂直或对角线轮廓的端点
    # cv2.CHAIN_APPROX_TC89_L1 : Ten_Chinl近似算法的一种
    # cv2.CHAIN_APPROX_TC89_KCOS : Ten_Chinl近似算法的一种

# contours：检测出的所有轮廓，list类型，每一个元素都是某个轮廓的像素坐标数组
# hierarchy：轮廓之间的层次关系


# 极点：opencv将轮廓的最左端、最右端、最顶端，最底端的像素点称为极点
for ct in contours:
    left = tuple(ct[ct[:, :, 0].argmin()][0])
    right = tuple(ct[ct[:, :, 0].argmax()][0])
    top = tuple(ct[ct[:, :, 1].argmin()][0])
    bottom = tuple(ct[ct[:, :, 1].argmax()][0])


# 计算轮廓的几何重心坐标
    # 计算轮廓矩
    retval = cv2.moments(array)
    # array: 轮廓的点数组
    # retval：计算得到的矩特征对象
    # 由零阶矩和一阶矩就可以计算出重心坐标
    (x, y) = (int(retval['m10']/retval['m00']), int(retval['m01']/retval['m00']))


# 计算轮廓的周长
retval = cv2.arcLength(curve, closed)
# curve： 获取到的图像轮廓的点数组
# closed： 表示获取到的图像轮廓是否是封闭的
# retval：图像轮廓的周长


# 计算轮廓的面积
retval = cv2.contourArea(contour, oriented)
# contour：获取到的图像轮廓的点数组
# oriented：可选，默认为False；若为True，根据轮廓方向（顺时针或者逆时针）返回带符号的面积值





'''绘制轮廓'''
result = cv2.drawContours(img, contours, contourIdx, color, thickness, lineType, hierarchy, maxLevel, offset)
# img：被绘制的原始图像，可以是多通道图像，总而言之，就是需要被绘制的图像
# contours：由findContours（）得到的轮廓列表
# contourIdx：绘制轮廓的索引，如果为-1，则绘制所有轮廓
# color：绘制的颜色，使用RGB格式
# thickness：可选，代表画笔的粗细程度，若为-1，则绘制所有轮廓
# lineType：可选，绘制轮廓的线条类型
# hierarchy：可选，由findContours（）方法得出的层次关系
# maxLevel：可选，绘制轮廓的层次深度，最深绘制第maxLevel层
# offset：可选，偏移量，可以改变会直接过的位置
# result：可以不返回，则对原图像绘制


#简单示例代码

img = cv2.imread('flower.png')
img = cv2.medianBlur(img ,5)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
t, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
contours, hierarchy = cv2.findContours(binary, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
cv2.drawContours(img, contours, -1, (0, 0, 255), 2)
cv2.imshow('contours', img)
cv2.waitKey()
cv2.destroyAllWindows()





'''轮廓拟合'''
# 拟合就是将平面上的一系列的点，用一条光滑的曲线连接起来
# 轮廓的拟合就是将凹凸不平的轮廓用平整的几何图形体现出来

'''最小矩形包围框'''
retval = cv2.boundingRect(array)
# array：轮廓数组
# retval：元组类型，包含四个整数值。分别是最小矩形包围框的左上角顶点的横坐标和纵坐标，矩形的宽和高


'''最小圆形包围框'''
center, radius = cv2.minEnclosingCircle(points)
# points：轮廓数组
# center：元组类型，包含两个浮点值。分别是圆心的横纵坐标
# radius：浮点类型，最小圆形包围框的半径
# 注意绘制图形时要转换为整型


'''最小三角包围框'''
retval, triangle = cv2.minEnclosingTriangle(points)
# points：轮廓数组
# retval：最小三角形的面积
# triangle：最小三角形的三个顶点的坐标数组， 对于其中元素的访问：tuple（triangle[][]）
# 绘制图形就是绘制线


'''最优椭圆包围框'''
retval = cv2.fitEllipse(points)
# points：轮廓数组
# retval：包含了最优拟合椭圆轮框的中心点，轴长度，旋转角度信息
cv2.ellipse(img, retval, (0, 0, 255), 2)    # 绘制椭圆






'''凸包'''
# 找出图形最外层的端点，并将其连接起来。凸包每一处都是凸出来的，即任意三个点所组成的内角均小于180

hull = cv2.convexHull(points, clockwise, returnPoints)
# points：轮廓数组
# clockwise：可选，布尔型。为True，点按顺时针排序；为False，点按逆时针排序
# returnPoints：可选，布尔型。为True，返回点坐标；为False，返回点索引。默认为True
# hull：凸包的点阵数组
cv2.polylines(img, [hull], True, (0, 0, 255), 2)    # 绘制凸包






