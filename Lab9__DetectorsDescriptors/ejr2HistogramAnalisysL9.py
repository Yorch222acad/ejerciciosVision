import cv2
import numpy as np
import matplotlib.pyplot as plt

# Load two example images
img1 = cv2.imread("object1,jpg", 0)
img2 = cv2.imread("object2.jpg", 0)

# Compute normalized histogram (32 bins)
hist1 = cv2.calcHist([img1], [0], None, [32], [0,256]).flatten()
hist2 = cv2.calcHist([img2], [0], None, [32], [0,256]).flatten()

hist1 /= hist1.sum()
hist2 /= hist2.sum()

# Variance of features
print("Variance of hist1:", np.var(hist1))
print("Variance of hist2:", np.var(hist2))