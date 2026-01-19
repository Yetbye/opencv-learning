import cv2
import numpy as np



'''掩模（掩码）'''
# 覆盖原始图像，仅暴露原始图像的 "ROI" 的图像

# 创建简单示例
mask = np.zeros((150, 150, 3), np.uint8)
mask[50: 100, 20: 80, :] = 255;





'''图像的加法运算'''
# 具体而言就是，array数组相加
dst = cv2.add(src1, src2, mask, dtype)
# mask, 可选参数
# dtype， 可选参数，代表图像深度
# 如果和值大于255， 则取255

# 如果使用 dst = src1 + src2， 如果大于255，则取余数

# 底片（即原图像反色）
dst = 255 - img





'''图像的位运算'''
# 每个像素转为二进制数，进行位运算

#　按位与
dst = cv2.bitwise_and(src1, src2, mask)

# 与纯白色像素做与运算， 结果为原值
# 与纯黑色像素做与运算， 结果为纯黑像素



# 按位或
dst = cv2.bitwise_or(src1, src2, mask)

# 与纯白色像素做或运算， 结果为纯白像素
# 与纯黑色像素做或运算， 结果为原值



# 按位取反
dst = cv2.bitwise_not(src, mask)
### 颜色效果完全相反



# 按位异或
dst = cv2.bitwise_xor(src1, src2, mask)

# 与纯白色像素做异或运算， 结果为取反值
# 与纯黑色像素做异或运算， 结果为原值

# 执行两次异或，便可得到原图像，因此异或运算可以实现图像的加密与解密

def encode(img, img_key):   # 加密与解密
    result = cv2.bitwise_xor(img, img_key)
    return result

flower = cv2.imread("flower.jpg")
# 生成密钥
rows, colmns, channel = flower.shape
img_key = np.random.randint(0, 236, (rows, colmns, 3), np.uint8)
# 加密
result = encode(flower, img_key)
# 解密
result = encode(result, img_key)





'''位运算的应用'''
# “粘贴”带透明区域的图像





'''合并图像'''

# 加权和 --- 实现融合（水印）

dst = cv2.addWeighted(src1, alpha, src2, beta, gamma)
# alpha 与 beta 分别代表图像的权重
# gamma：在结果上添加的标量， 值越大，图像越亮，可以为负，图像变暗




# 覆盖
# --- 将前景图像显示在背景图像中，前景图像会遮挡背景图像

# 实现方法：直接从a图象中获取像素再赋值给b图象中的区域

# 对于透明图像（比如拼接禁止吸烟标志）
def overlay_img(img, img_over, img_over_x, img_over_y):
    img_h, img_w,