import cv2
import numpy as np



'''腐蚀'''
# 腐蚀能实现让图像沿着自己的边界收缩。通过“核”（kernel，可以有多种形状）实现。这里可以查阅实现原理，本质就是取相邻最小值

dst = cv2.erode(src, kernel, anchor, iterations, borderType, borderValue)
# scr:原始图像； dst：经过腐蚀之后的图像
# kernel： 腐蚀使用的核
# anchor： 核的锚点位置，默认为中心位置
# iterations： 腐蚀操作的迭代次数，默认值为1
# borderType： 可选， 代表边界样式
# borderValue： 可选， 代表边界值

# 通常使用numpy创建核数组
k = np.ones((5,5), np.uint8)





'''膨胀'''
# 与服饰相反，可以让图像沿着自己的边界扩张。通过“核”实现。这里可以查阅实现原理，本质就是取相邻最大值

dst = cv2.dilate(src, kernel, anchor, iterations, borderType, borderValue)

# 利用膨胀操作可以在图像上实现“近视眼”效果（核要取适中偏大一点）





'''开运算'''

# 开运算就是：先进行腐蚀，再进行膨胀。作用：消除小噪声，平滑边缘，保留大目标 （抹除外部细节）
#  也就是：
dst = cv2.erode(img, kernel)
dst = cv2.dilate(dst, kernel)




'''闭运算'''

# 闭运算：先进行膨胀，再进行腐蚀。填充内部空洞，连接邻近目标，平滑边缘。（抹除内部细节）
# 也就是说：
dst = cv2.dilate(img, kernel)
dst = cv2.erode(dst, kernel)





'''形态学方法'''

# opencv 提供了一个形态学方法的API
dst = cv2.morphologyEx(src, op, kernel, anchor, iterations, borderType, borderValue)

# op就是 一些形态学方法的类型。 如下：
cv2.MORPH_ERODE    # 腐蚀
cv2.MORPH_DILATE    # 膨胀
cv2.MORPH_OPEN      # 开运算
cv2.MORPH_CLOSE     # 闭运算
cv2.MORPH_GRADIENT    # 梯度运算
cv2.MORPH_TOPHAT    # 顶帽运算
cv2.MORPH_BLACKHAT    # 黑帽运算



# 梯度运算
# 可以理解为像素的变化幅度 。原理：让图像的膨胀图像减去原图的腐蚀图像，可以得到原图的轮廓图像


# 顶帽运算
# 原理：让原图减去原图的开运算图像，可以得到仅有原图外部细节的图像（突兀的高像素值部分）


# 黑帽运算
# 原理：让原图的闭运算图像减去原图，可以得到仅有原图内部细节的图像（突兀的高像素值部分）