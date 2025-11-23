import cv2
import matplotlib.pyplot as plt
import numpy as np

Oimg = cv2.imread("ImgOriginales/Lenna.png",0)
Bimg = np.copy(Oimg)
ht, wt = Oimg.shape
b = 100
plt.subplot(1, 2, 1)
plt.gray()
plt.imshow(Oimg)
plt.title("Original Image")
# Brightness Adjustment - g(x,y) = f(x,y) + c
for row in range(0,ht):
  for col in range(0,wt):
    Pval = Oimg[row,col]
    PvalB = int(Pval)+b
    if PvalB<=255 and PvalB>=0:
      Bimg[row,col] = PvalB
    elif PvalB>255:
      Bimg[row,col] = 255
    else:
      Bimg[row,col] = 0
plt.subplot(1, 2, 2)
plt.imshow(Bimg)
plt.title("Brightened Image")
plt.show()