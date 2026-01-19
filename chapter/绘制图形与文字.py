import cv2
import numpy as np



'''线段的绘制'''
img = cv2.line(canvas, pt1, pt2, color, thickness)
# canvas为画布，依然是张量
# pt1, pt2 分别是线段的起点坐标和终点坐标（按像素位置的置换坐标），即使用的是传统的笛卡尔坐标，而非矩阵
# color指定线段的颜色，利用BGR值表示
# thickness指定线段的粗细（宽度）

# 实例：绘制100条全随机线段
np.random.uniform(low, high, size)
# unniform()的作用是从一个均匀分布的数据中随机采样，其返回值是float类型
# low是采样下界，float类型，默认值为0.0
# high是采样上界，float类型，默认值为1.0
# size为输出数据的规模，为int或者元组. 默认为1

canvas = np.zeros((300, 300, 3), np.uint8)
for i in range(100):
    pt1x = int(np.random.uniform(0, 301))
    pt1y = int(np.random.uniform(0, 301))
    pt2x = int(np.random.uniform(0, 301))
    pt2y = int(np.random.uniform(0, 301))
    b = int(np.random.uniform(0 ,256))
    g = int(np.random.uniform(0 ,256))
    r = int(np.random.uniform(0 ,256))
    thickness = int(np.random.uniform(0, 6))
    canvas = cv2.line(canvas, (pt1x, pt1y), (pt2x, pt2y), (b, g, r), thickness)
cv2.imshow('lines', canvas)
cv2.waitKey()
cv2.destroyAllWindows()





'''矩形的绘制'''
img = cv2.rectangle(canvas, pt1, pt2, color, thickness)
# 既可以绘制矩形边框，又可以绘制实心矩形
# pt1是矩形的左上角坐标， pt2是矩形的右下角坐标
# thickness是线条宽度，当其为-1时，代表绘制实心矩形




'''圆形的绘制'''
# 与矩形的绘制差不多
img = cv2.circle(img, center, radius, color, thickness)
# center 为圆心的坐标， radius为半径长度

# 同理，我们可以绘制一些随机实心圆
canvas = np.zeros((300, 300,3), np.uint8)
for i in range(28):
    center_x = np.random.randint(0, 300)
    center_y = np.random.randint(0, 300)
    radius = np.random.randint(11, 71)
    color = np.random.randint(0, 256, size=3).tolist()
    cv2.circle(canvas, (center_x, center_y), radius, color, -1)
cv2.imshow('circles', canvas)
cv2.waitKey()
cv2.destroyAllWindows()




'''绘制多边形'''
# 可以理解为将线条汇总到一处
img = cv2.polylines(canvas, pts, isClosed, color, thickness)
# pts是各个顶点的坐标组成的列表（绘制时依次连接）， 属于numpy的数组类型(ndarray)
# pts 应该是一个三维数组，其形状为 (n, 1, 2)，这里的 n 表示多边形顶点的数量。1 是一个固定的中间维度，2 代表每个顶点的 (x, y) 坐标。
# pts 初始是二维数组 (n, 2) 的形状，不过 cv2.polylines 会自动处理这种情况。但为了避免混淆，也可以显式地将其转换为 (n, 1, 2) 的形状
# 比如：pts = pts.reshape((-1, 1, 2))
# pts 需要作为列表的元素传入，即便只有一个多边形也是如此。[pts] 就把 pts 数组封装到了列表中
# isClosed 代表多边形是否闭合（即是否绘制首尾相接的线段） 为bool型
# 不支持实心绘制，即thickness应为正数

# 实例：绘制五角星
canvas = np.zeros((300, 300, 3), np.uint8)
pts = np.array([[50,130], [260,130], [90,250], [155,55], [220, 250]], np.int32)
img = cv2.polylines(canvas, pts, True, (0,0,255), -1)
cv2.imshow('star', img)
cv2.waitKey()
cv2.destroyAllWindows()





'''文字的绘制'''

img = cv2.putText(canvas, text, org, fontFace, fontScale, color, thickness, lineType, bottomLeftOrigin)
# canvas：画布
# text：要绘制的文字
# org：文字在画布中的左下角坐标（当bottomLeftOrigin为False时）
# fontFace：字体样式，可供选择
# fontScale：字体大小
# lineType：指定绘制文本时线条的类型，也就是文本的边缘绘制方式，它决定了文本的抗锯齿效果和线条的连接方式。（不深入探讨，可询问AI）
# bottomLeftOrigin:布尔型参数，用于指定文本的原点位置。False（默认值）：文本的原点 org 是文本左下角的位置。True：文本的原点 org 是文本左上角的位置。
# 后三个都是可选参数，影响不大

# 其中 fontFace可以混加，比如需要斜体内容：
fontStyle = cv2.FONT_HERSHEY_TRIPLEX + cv2.FONT_ITALIC

# 当bottomLeftOrigin为True时，文字将呈现垂直镜像效果




'''动态绘制图形'''
# 1. 计算运动轨迹获取坐标变化
# 2. 利用time模块更新每一帧运动的图像，大于一定帧数更新的频率即可获得动画效果

# 实例： 平面小球碰撞反弹
