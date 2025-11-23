"""
- Realiza un redimensionamiento de la imagen "manzana", manteniendo la relación de aspecto
- Equalización de la imagen
- Histograma de la imagen original y la equalizada
- Binarización de la imagen original y la equalizada
-----------------------------------------------
Nuevos usos de la librería cv2
- Equalización
Nuevos usos de la librería plt
- Histogramas
"""

import cv2
import matplotlib.pyplot as plt
from PIL import Image
import numpy as np

img = Image.open("ImgOriginales/Manzana.jpg")
MimgOr = np.array(img)
print("Shape:", MimgOr.shape) # (height, widht, channels)
sY, sX = MimgOr.shape
sXr = int(sX/3)
sYr = int(sY/3)
img = cv2.imread("ImgOriginales/Manzana.jpg", 0)
imgRz = cv2.resize(img, (sXr, sYr))

imgEq = cv2.equalizeHist(imgRz)
cv2.imshow("Original", imgRz)
cv2.imshow("imgEq", imgEq)
cv2.waitKey(0)

#===================================================================

# Compare histograms
plt.figure(figsize=(10,4))
plt.subplot(1,2,1)
plt.hist(img.ravel(), bins=256, range=[0, 256])
plt.title("Original")
#------------------------------------
plt.subplot(1,2,2)
plt.hist(img.ravel(), bins=256, range=[0, 256])
plt.title("imgEq")
plt.show()

#===================================================================

T = 128
MimgRz = np.array(imgRz)
MimgEq = np.array(imgEq)
sx = 0
sy = 0
while sx < sXr:
    while sy < sYr:
        val = int(MimgRz[sy][sx])
        if val <= T:
            MimgRz[sy][sx] = 0
            MimgEq[sy][sx] = 0
        else:
            MimgRz[sy][sx] = 255
            MimgEq[sy][sx] = 255    
        sy+=1
    sy=0
    sx+=1

#===================================================================

print("Binarización de matriz original y equalizada")
print("Matriz Original")
print(MimgRz)
print("Matriz Binary Treshold")
print(MimgEq)
imgRz = Image.fromarray(MimgRz)
imgEq = Image.fromarray(MimgEq)
imgRz.show()
imgEq.show()
imgEq.save("ImgCreadas/ManzanaEqualizada.jpg")