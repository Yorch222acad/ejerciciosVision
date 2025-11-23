import cv2
import matplotlib.pyplot as plt
import numpy as np

img = cv2.imread("ImgOriginales/Lenna.png",0)
knl = (1/9)*np.array([
  [1,1,1],
  [1,1,1],
  [1,1,1]])

ht, wt = img.shape
Kht, Kwt = knl.shape
sub_image = np.empty((Kht,Kwt))

#Valid Convolution Size
output_size = [ht-Kht+1, wt-Kwt+1]

#Manual Convolution
aux = []
for r in range(0,ht-2):
  for c in range(0,wt-2):
    sub_image[0:Kht, 0:Kwt] = img[r:r+Kht,c:c+Kwt]

    if c<wt-1 and r < ht-1:
      result = abs(int(np.sum(knl*sub_image)))
      binary_string = np.binary_repr(result)
      new_number = binary_string[-8:]
      decimal_number = int(new_number,2)
      aux.append(decimal_number)

reshaped_matrix = np.array(aux).reshape((output_size[0], output_size[1]))
plt.subplot(1,2,1)
plt.imshow(img)
plt.subplot(1,2,2)
plt.imshow(reshaped_matrix)
plt.show()