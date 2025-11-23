"""
Convolución manual con 3 kernels distintos
---------------------------
- Smoothing
- Edge detection
- Sharpening
"""

import cv2
import matplotlib.pyplot as plt
import numpy as np

img = cv2.imread("ImgOriginales/Lenna.png",0)
kernel_1 = (1/9)*np.array([
  [1,1,1],
  [1,1,1],
  [1,1,1]])
kernel_2 = np.array([
  [-1,-1,-1],
  [-1,8,-1],
  [-1,-1,-1]])
kernel_3 = np.array([
  [0,-1,0],
  [-1,5,-1],
  [0,-1,0]])
kernelUsed = kernel_3

height, width = img.shape
k_height, k_width = kernelUsed.shape
sub_image = np.empty((k_height,k_width))

#Valid Convolution Size
output_size = [height-k_height+1, width-k_width+1]

#Manual Convolution
aux = []
for r in range(0,height-2):
  for c in range(0,width-2):
    sub_image[0:k_height, 0:k_width] = img[r:r+k_height,c:c+k_width]

    if c<width-1 and r < height-1:
      result = abs(int(np.sum(kernelUsed*sub_image)))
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