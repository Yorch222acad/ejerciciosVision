import cv2
import numpy as np

cap = cv2.VideoCapture(0)

fps = cap.get(cv2.CAP_PROP_FPS)
frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

print(f"FPS: {fps}, Frame Count: {frame_count}, Width: {width}, Height: {height}")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frameHSV = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)

    lowBlue, highBlue = (90,120,0), (120,255,255)

    mBlue = cv2.inRange(frameHSV, np.array(lowBlue), np.array(highBlue))
    kernel = np.ones((5,5), np.uint8)
    mask = cv2.morphologyEx(mBlue, cv2.MORPH_CLOSE, kernel)

    # Aplicar máscara sobre imgR: lo que está en la máscara se vuelve blanco
    result = cv2.bitwise_or(frame, frame, mask=mask)

    #frameG = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) # Para capturar en gris
    cv2.imshow('Video Playback', result)
    if cv2.waitKey(30) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()