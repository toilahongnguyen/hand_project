import cv2
import time
import os # Thư viện để làm việc với hệ thống tập tin

wCam, hCam = 640, 480  # Kích thước video

cap = cv2.VideoCapture(0)  # Mở camera mặc định (ID = 0)
cap.set(3, wCam)  # Đặt chiều rộng của video
cap.set(4, hCam)  # Đặt chiều cao của video

while True:
    success, img = cap.read()  # Đọc ảnh từ camera
    cv2.imshow("Finger Counter", img)  # Hiển thị video
    cv2.waitKey(1)  # Đợi 1 mili giây
