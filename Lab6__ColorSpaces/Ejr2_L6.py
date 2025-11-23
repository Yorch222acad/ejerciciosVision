import cv2
from PIL import Image
import numpy as np

img = cv2.imread("ImgOriginales/Lenna.png",1)

imgRgb = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
imgHsv = cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
imgLab = cv2.cvtColor(img,cv2.COLOR_BGR2LAB)

Mr,Mg,Mb = cv2.split(imgRgb)
h,s,v = cv2.split(imgHsv)
l,a,b = cv2.split(imgLab)

cv2.imshow("Intensity values of Red", Mr)
cv2.imshow("Intensity values of Green", Mg)
cv2.imshow("Intensity values of Blue", Mb)

#=================================================

red = Mr[1][1]
green = Mg[1][1]
blue = Mb[1][1]

pxlV = [red, green, blue]
print("List of pixel", pxlV)

#=================================================

dY, dX = Mr.shape
MimgZero = np.zeros((dY, dX), dtype=np.uint8)  

imgWRed = cv2.merge((MimgZero, Mg, Mb))
imgWGreen = cv2.merge((Mr, MimgZero, Mb))
imgWBlue = cv2.merge((Mr, Mg, MimgZero))

cv2.imshow("imgWred", imgWRed)
cv2.imshow("imgWgreen", imgWGreen)
cv2.imshow("imgWblue", imgWBlue)

cv2.imshow("img_OR", img)
cv2.waitKey(0)
cv2.destroyAllWindows()