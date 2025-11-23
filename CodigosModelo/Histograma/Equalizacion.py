# sk = (L-1)*sum(pj(rj))

import cv2
import matplotlib.pyplot as plt
import numpy as np

Oimg = cv2.imread("ImgOriginales/Lenna.png",0)

ht, wt = Oimg.shape
HnumVal = np.zeros(256, dtype=np.uint64)

for i in range(ht):
  for j in range(wt):
    Pval = Oimg[i, j]
    HnumVal[Pval] += 1

pixel_values = np.arange(256)
Nlist = HnumVal/(ht*wt)
CDF = []
acc = 0
print(len(Nlist))
for i in range(0,len(Nlist)):
  acc += Nlist[i]
  s_K = round((256-1)*acc)
  CDF.append(s_K)
Eimg = np.empty((ht, wt))

for i in range(ht):
  for j in range(wt):
    Pval = Oimg[i, j]
    Eimg[i,j] = CDF[Pval]

plt.subplot(1, 2, 1)
plt.gray()
plt.imshow(Oimg)
plt.title("Original Image")

plt.subplot(1, 2, 2)
plt.imshow(Eimg)
plt.title("Histogram Equalized Image")
plt.show()