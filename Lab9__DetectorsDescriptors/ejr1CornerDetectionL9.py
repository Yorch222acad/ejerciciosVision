import cv2
import numpy as np
from PIL import Image

img = cv2.imread('ImgOriginales\CodigoQr.jpg', cv2.IMREAD_GRAYSCALE)
assert img is not None, "file could not be read, check with os.path.exists()"

# Detector-only (corners)
corners = cv2.goodFeaturesToTrack(img, 50, 0.01, 10)

# Detector + Descriptor (ORB)
orb = cv2.ORB_create()
keypoints, desc = orb.detectAndCompute(img, None)

corners = np.int32(corners).reshape(-1, 2)

sY, sX = img.shape
MdetcCorners = np.zeros((sY, sX))
iY, iX = corners.shape
sx = sy = ix = iy = 0

while sx < sX:
    while sy < sY:
        while iy < iY:
            if sx == corners[iy][0] and sy == corners[iy][1]:
                MdetcCorners[sy][sx] = 255
            iy+=1
        sy+=1
        iy=0
    sy=0
    sx+=1

ImgMdetcCorners = Image.fromarray(MdetcCorners.astype(np.uint8))

print(MdetcCorners)
ImgMdetcCorners = Image.fromarray(MdetcCorners)
ImgMdetcCorners.show()
ImgMdetcCorners.save("ImgCreadas/ImgMdetcCorners.jpg")


img2 = cv2.imread('ImgCreadas/ImgMdetcCorners.jpg', cv2.IMREAD_GRAYSCALE)
kernel = np.ones((5,5),np.uint8)
dilation = cv2.dilate(img,kernel,iterations = 1)
cv2.imshow("Dilation", dilation)
cv2.waitKey(0)
cv2.destroyAllWindows()