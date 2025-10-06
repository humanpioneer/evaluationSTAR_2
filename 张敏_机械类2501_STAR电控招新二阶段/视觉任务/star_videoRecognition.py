import cv2
import numpy as np
video=cv2.VideoCapture("task_2.mp4")#读入视频
if not video.isOpened():
    print("Sorry,there is a mistake.")
    exit()
#获取图像数据
fps = video.get(cv2.CAP_PROP_FPS)#帧率
width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))#宽度高度

fourcc = cv2.VideoWriter_fourcc(*'mp4v')#指定视频的压缩编码格式
out = cv2.VideoWriter('final_video.mp4', fourcc, fps, (width, height))
#将处理后的视频保存
lower_green = np.array([35, 40, 40])
upper_green = np.array([77, 255, 255])#定义绿色
while video.isOpened():
    ret,frame=video.read()
    if not ret:
        break#逐帧处理
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)#转换为适用于进行颜色识别的HSV模式
    mask=cv2.inRange(hsv,lower_green,upper_green)
    result = cv2.bitwise_and(frame, frame, mask=mask)#将非绿色转为黑色
    out.write(result)
    cv2.imshow('Result', result)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
video.release()
out.release()
cv2.destroyAllWindows()
