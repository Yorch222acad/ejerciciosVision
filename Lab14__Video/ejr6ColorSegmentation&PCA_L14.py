import cv2
import numpy as np
import math
import matplotlib.pyplot as plt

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

    lowBlue, highBlue = (0,120,0), (50,255,255)

    mBlue = cv2.inRange(frameHSV, np.array(lowBlue), np.array(highBlue))
    kernel = np.ones((5,5), np.uint8)
    mask = cv2.morphologyEx(mBlue, cv2.MORPH_CLOSE, kernel)

    # Aplicar máscara sobre imgR: lo que está en la máscara se vuelve blanco
    result = cv2.bitwise_or(frame, frame, mask=mask)

    gray = cv2.cvtColor(result, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, 160, 255, cv2.THRESH_BINARY_INV)

    kernel = np.ones((3, 3), np.uint8)
    binary = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)

    vis = result.copy()

    contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

    scale = 0.02 * (result.shape[0] + result.shape[1])

    for i, cnt in enumerate(contours, start=1):
        if cv2.contourArea(cnt) < 1000:
            continue

        cv2.drawContours(vis, [cnt], -1, (0, 0, 255), 2)

        data_pts = np.array(cnt, dtype=np.float64).reshape(-1, 2)
        mean, eigenvectors, eigenvalues = cv2.PCACompute2(data_pts, mean=np.empty((0)))
        center = tuple(np.round(mean[0]).astype(int))

        cv2.circle(vis, center, 3, (255, 0, 255), 2)

        p1 = (int(center[0] + eigenvectors[0, 0] * scale),
            int(center[1] + eigenvectors[0, 1] * scale))
        p2 = (int(center[0] - eigenvectors[1, 0] * scale),
            int(center[1] - eigenvectors[1, 1] * scale))

        cv2.arrowedLine(vis, center, p1, (0, 255, 0), 2, tipLength=0.2)   # major axis
        cv2.arrowedLine(vis, center, p2, (255, 255, 0), 2, tipLength=0.2) # minor axis

        angle = math.degrees(math.atan2(eigenvectors[0, 1], eigenvectors[0, 0]))
        cv2.putText(vis, f"{i}: {angle:.1f}°", (center[0] + 10, center[1] - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

    #frameG = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) # Para capturar en gris
    imgPCA = cv2.cvtColor(vis, cv2.COLOR_BGR2RGB)
    cv2.imshow('Video Playback', imgPCA)
    if cv2.waitKey(30) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()