import cv2 as cv
import numpy as np

# img = cv.imread('ImgOriginales/LineasBlancasFondoNegro_BlackWhite2.jpg', cv.IMREAD_GRAYSCALE)
# assert img is not None, "file could not be read, check with os.path.exists()"
img2 = cv.imread('ImgOriginales/MujerConPecas_BlackWhite2.jpg', cv.IMREAD_GRAYSCALE)
assert img2 is not None, "file could not be read, check with os.path.exists()"
img3 = cv.imread('ImgOriginales/NieveFondoBlanco_BlackWhite.jpg', cv.IMREAD_GRAYSCALE)
assert img3 is not None, "file could not be read, check with os.path.exists()"
img4 = cv.imread('ImgOriginales\AutoRayado.jpg', cv.IMREAD_GRAYSCALE)
assert img4 is not None, "file could not be read, check with os.path.exists()"
#-----------------------------------------------------------------------------------------
kernel = np.ones((5,5),np.uint8)
#dilation = cv.dilate(img,kernel,iterations = 1)
closing = cv.morphologyEx(img2, cv.MORPH_CLOSE, kernel)
opening = cv.morphologyEx(img3, cv.MORPH_OPEN, kernel)
erosion = cv.erode(img4,kernel,iterations = 1)
#=========================================================================================
# cv.imshow("Original 1", img)
cv.imshow("Original 2", img2)
cv.imshow("Original 3", img3)
cv.imshow("Original 3", img4)
#---------------------------------
#cv.imshow("Dilation", dilation)
cv.imshow("Closing", closing)
cv.imshow("Opening", opening)
cv.imshow("Erosion", erosion)
cv.waitKey(0)
cv.destroyAllWindows()

