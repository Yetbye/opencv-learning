import cv2
import numpy as np


'''读取并显示摄像头视频'''
# 摄像头的初始化
capture = cv2.VideoCapture(index)  # 可以再加上一个参数避免警告：cv2.CAP_DSHOW
# capture: 要打开的摄像头
# index：摄像头的设备索引，0为内置摄像头

# 检验摄像头初始化是否成功
retval = capture.isOpened()

# 读取
retcal, image = capture.read()
# retval: 是否读到帧
# image： 读取到的帧

# 摄像头的关闭
capture.release()




'''使用VideoCapture类'''

# 视频是流畅的图像切换，处理视频所用的方法与处理图像所用的方法是相同的


"""播放视频文件"""

# VideoCapture()还可用于初始化视频文件
video = cv2.VideoCapture(filename)

while video.isOpened():
    retval, image = video.read()
    if retval == True:
        cv2.imshow('Video', image)
    else:
        break
    key = cv2.waitKey(time)  # 使用该方法可以控制视频的播放速度（在多少毫秒播放完一帧）



'''转换视频的色彩空间'''

while video.isOpened():
    retval, image = video.read()
    if retval == True:
        img_gray = cv2.cvtColor(img_Color, cv2.COLOR_BGR2GRAY)
        cv2.imshow("gray", img_gray)
    else:
        break



'''分解视频'''
video = cv2.VideoCapture("filename")
frame_name = 1
while video.isOpened():
    retval, frame = video.read()
    if retval == True:
        cv2.imwrite("image/"+str(frame_name)+".jpg", frame)
    else:
        break
    frame_name = frame_name + 1
    cv2.waitKey(1)    # 1ms后播放视频的下一帧
video.release()



'''视频播放的暂停与继续'''
# 主要就是键盘交互的实现
video = cv2.VideoCapture('filename')
while video.isOpened():
    retval, image = video.read()

    cv2.namedWindow("Video", 0)
    cv2.resizeWindow("Video", 420, 300)
    if retval == True:
        cv2.imshow("Video", image)
    else:
        break
    key = cv2.waitKey(50)
    if key == 32:         # 如果按下空格键
        cv2.waitKey(0)       # 无限等待用户按下键盘按键的时间
        continue         # 再次按下空格键， 继续播放
    if key == 27:     # 如果按下Esc键
        break
    video.release()    # 关闭视频文件
    cv2.destroyAllWindows()     # 销毁所有窗口



'''获取视频文件的属性'''

retval = cv2.VideoCapture.get(propId)

# retval: 获取到与propId对应的属性值
# propID： 视频文件的属性值，见属性表如下




'''保存视频文件'''

writer = cv2.VideoWriter(filename, fourcc, fps, frameSize)
# filename：保存视频是时的路径
# fourcc：用四个字符表示的视频编码格式
# fps：帧速率
# frameSize：