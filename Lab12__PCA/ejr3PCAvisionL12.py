import cv2
import numpy as np
import math
import matplotlib.pyplot as plt

img = cv2.imread("ImgOriginales\AspasDeVentilador.jpg")
if img is None:
    raise IOError("Could not read image")

vis = img.copy()

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, binary = cv2.threshold(gray, 160, 255, cv2.THRESH_BINARY_INV)

kernel = np.ones((3, 3), np.uint8)
binary = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)

contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

scale = 0.02 * (img.shape[0] + img.shape[1])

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

plt.figure(figsize=(8, 6))
plt.subplot(1, 2, 1)
plt.imshow(binary, cmap='gray')
plt.title("Binary Threshold + Contours")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(cv2.cvtColor(vis, cv2.COLOR_BGR2RGB))
plt.title("Contours + PCA Orientation")
plt.axis("off")

plt.tight_layout()
plt.show()

cv2.imwrite("pca_output.png", vis)