import cv2 as cv
import numpy as np

# Камераны іске қосу
cap = cv.VideoCapture(0)

while True:
    # Кадрды алу
    ret, frame = cap.read()
    if not ret:
        break

    # BGR → HSV
    hsv = cv.cvtColor(frame, cv.COLOR_BGR2HSV)

    # ===== ТҮСТЕР ДИАПАЗОНЫ =====

    # КӨК
    lower_blue = np.array([101, 100, 100])
    upper_blue = np.array([130, 255, 255])

    # ЖАСЫЛ
    lower_green = np.array([36, 100, 100])
    upper_green = np.array([85, 255, 255])

    # ҚЫЗЫЛ (2 диапазон)
    lower_red1 = np.array([0, 100, 100])
    upper_red1 = np.array([10, 255, 255])

    lower_red2 = np.array([160, 100, 100])
    upper_red2 = np.array([179, 255, 255])

    # ===== МАСКАЛАР =====
    mask_blue = cv.inRange(hsv, lower_blue, upper_blue)
    mask_green = cv.inRange(hsv, lower_green, upper_green)
    mask_red1 = cv.inRange(hsv, lower_red1, upper_red1)
    mask_red2 = cv.inRange(hsv, lower_red2, upper_red2)

    mask_red = cv.bitwise_or(mask_red1, mask_red2)

    # Барлық маскаларды біріктіру
    mask_all = cv.bitwise_or(mask_blue, mask_green)
    mask_all = cv.bitwise_or(mask_all, mask_red)

    # Масканы кадрға қолдану
    result = cv.bitwise_and(frame, frame, mask=mask_all)

    # ===== КӨРСЕТУ =====
    cv.imshow("Original", frame)
    cv.imshow("Mask (All Colors)", mask_all)
    cv.imshow("Detected Objects", result)

    # ESC басылса — шығу
    if cv.waitKey(5) & 0xFF == 27:
        break

cap.release()
cv.destroyAllWindows()

#Барлық түсті бір маскаға біріктіреді
#Экранда 3 терезе көрсетеді:
#Original — бастапқы кадр
#Mask — анықталған түстер
#Detected Objects — түсті объектілер