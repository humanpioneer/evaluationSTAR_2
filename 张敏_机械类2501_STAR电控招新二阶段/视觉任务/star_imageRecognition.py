import cv2
import numpy as np
img = cv2.imread("task.png")
cv2.imshow("task",img)
cv2.waitKey(0)
cv2.destroyAllWindows()#显示图像
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)#转换为适合用来做颜色区分的HSV颜色空间明度
light_green=np.array([35,43,46])
dark_green=np.array([77,255,255])#定义“绿色的色相饱和度明度
mask=cv2.inRange(hsv,light_green,dark_green)#把图像转换为二维，绿色为白，其他色为黑
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
#检测并存储轮廓
#遍历每一个轮廓，排除掉不符合要求(轮廓面积为0）的部分
for contour in contours:
    M=cv2.moments(contour)
    if M['m00'] != 0:
        cX = int(M['m10'] / M['m00'])
        cY = int(M['m01'] / M['m00'])
        #计算重心固定模式
        print(f"({cX},{cY})")
print("以上为该图片所有绿色色块的重心坐标")




