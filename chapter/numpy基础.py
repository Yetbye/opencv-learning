import numpy as np
import cv2


'''创建简单数组'''
np.array(object, dtype, copy, order, subok, ndmin)
# 参数解释可询问AI


# 创建指定维度(shape)和数据类型的未初始化数组
n = np.empty((2,3,6), dtype=)
# 元素会自动取随机值


# 创建用0填充的数组
n = np.zeros((3,4,5), dtype=np.uint8)


# 创建用1填充的数组
n = np.ones((3, 4, 5), dtype=np.uint8)


# 创建随机数组
np.random.randint(low, high=None, size=None, dtype=None)
# low：必选，随机整数范围的下限（包含）
# high：可选，随机整数范围的上限（不包含）；若缺省则范围是 [0, low)
# size：可选，指定输出数组的形状，如 (2, 3) 表示 2 行 3 列；缺省则返回单个随机整数
# dtype：可选，指定输出数组的数据类型，默认是 int




'''操作数组'''

# 相同shape的数组可以直接加减乘除幂 和 比较判断  （逐元素对应）

# 复制数组
n2 = np.array(n1, copy=True)
n2 = n1.copy()
copyImage = cv2.imread('img').copy()


'''创建图像'''

# 创建黑白图像 （举两个例子就够了）

## 在黑色图像内部绘制白色矩阵
width = 200
height = 100
img = np.zeros((height, width), np.uint8)
img[25:75, 50:100] = 255
cv2.imshow("img", img)
cv2.waitKey()
cv2.destroyAllWindows()

## 创建黑白相间的图像
width = 200
height = 100
img = np.zeros((height, width), np.uint8)
for i in range(0, width, 40):
    img[:, i:i+20] = 255
cv2.imshow("img", img)
cv2.waitKey()
cv2.destroyAllWindows()


# 创建彩色图像 原理都一样，创建的shape是三通道的

# 创建随机图像
# 随机图像的每一个像素都是随机生成的，由于相邻像素之间的值并不相近，无法组成有效的视觉信息。可以作为图像处理的干扰噪声或者图像加密的密钥

# 创建雪花点图像
width = 200
height = 100
img = np.random.randint(256, size=(height, width), dtype=np.uint8)  # 黑白版
img = np.random.randint(256, size=(height, width, 3), dtype=np.uint8)  # 彩色版
cv2.imshow('snow', img)
cv2.waitKey()
cv2.destroyAllWindows()




'''拼接图像'''
# 水平拼接
result = np.hstack(tup)
# 垂直拼接
result = np.vstack(tup)
# tup: 需要拼接的张量组成的元组, 所有被拼接的张量shape一致
# result 拼接后的结果张量














