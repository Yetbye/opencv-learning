import cv2
import numpy as np



'''放缩'''
# 随意更改图像的大小及比例

dst = cv2.resize(src, dsize, fx, fy, interpolation)
# dsize：输出图像的大小，格式为（宽，高）
# fx：可选，代表水平方向上的放缩比例（仅缩放照片大小，会自己计算）
# fy：可选，代表竖直方向上的放缩比例（仅缩放照片大小，会自己计算）
# 使用fx与fy实现图像放缩时，dsize必须设为None
# interpolation: 可选，代表放缩时插值（对像素的增减）的算法




'''翻转'''
dst = cv2.flip(src, flipCode)
# flipCode: 翻转类型：0：沿着X轴翻转；  正数：沿着Y轴翻转；  负数：同时沿着X轴，Y轴翻转




'''仿射变换'''
# 仿射变换：仍保持直线的“平直性”和“平行性”

dst = cv2.warpAffine(src, M, dsize, flags, borderMode, borderValue)
# M: 一个2行3列的矩阵， 据此变换图像中的像素位置
# dsize：输出图像的大小
# flags：可选，代表插值方式
# borderMode：可选，代表边界类型
# borderValue：可选，代表边界值，默认为零



# M：即仿射矩阵。形如[[a, b, c] [d, e, f]]。采用32位浮点格式
## 新x = 原x * a + 原y * b + c
## 新y = 原x * d + 原y * e + f
M = np.zeros((2 ,3), np.float32)
M = np.float32([[1, 2, 3], [4 ,5, 6]])



## 平移
# 即所有元素沿着X或Y轴移动

M = [[1 ,0, 水平移动距离], [0, 1, 垂直移动距离]]



## 旋转
# openCV提供了自动计算出旋转图像的 M矩阵 的方法

M = cv2.getRotationMatrix2D(center, angle, scale)
# center: 旋转的中心点坐标
# angle： 旋转的角度（正负分别代表逆时针与顺时针）
# scale：缩放比例，浮点型，如果取1， 则保持原比例



## 倾斜
# 效果理解：

M = cv2.getAffineTransform(src, dst)
# src：原图三个点坐标，格式为3行2列的32位浮点数列表
# dst：期望倾斜图像的对应的三个点的坐标（格式一致）





'''透视'''
# 实际表现是2D图像的扭曲变形

dst = cv2.warpPerspective(src, M, dsize, flags, borderMode, borderValue)
# 这里的透明矩阵 M 是一个3行3列的矩阵
M = cv2.getPerspectiveTransform(src, dst)
# src：原图四个点的坐标，格式为4行2列的32位浮点列表
# dst：透视图的四个点坐标，格式一致


# 示例：生成图书封面俯视图

w, h = 320, 480
img = cv2.imread('book.jpg')
tmp = cv2.GaussianBlur(img, (5, 5), 0)
tmp = cv2.Canny(tmp, 50, 120)
# 闭运算，保证边缘闭合
tmp = cv2.morphologyEx(tmp, cv2.MORPH_CLOSE, (15, 15), iterations=2)
# 检测轮廓
contours, _ = cv2.findContours(tmp, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
for c in contours:
    area = cv2.contourArea(c)
    if area > 10000:
        length = cv2.arcLength(c, True)
        approx = cv2.approxPolydp(c, 0.02 * length, True)
        pst1 = np.float32(approx)
        pst2 = np.float32([[w, 0], [0, 0], [0, h], [w, h]])
        M = cv2.getPerspectiveTransform(pst1, pst2)
        tmp = cv2.warpPerspective(img, M, (w, h))
cv2.imshow('img', img)
cv2.imshow('top view', tmp)
cv2.waitKey()
cv2.destroyAllWindows()





'''cmath模块'''

# 使图像呈现波浪效果
# cmath中复数的实部与虚部都是浮点数格式

