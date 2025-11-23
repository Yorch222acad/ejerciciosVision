import cv2
import numpy as np

img = cv2.imread("ImgOriginales/ElefanteClr.jpg")
lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
L,a,b = cv2.split(lab)

#Code to Histogram Equalization
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
L_enh = clahe.apply(L)

lab_enh = cv2.merge([L_enh,a,b])
enhanced = cv2.cvtColor(lab_enh, cv2.COLOR_LAB2BGR)

cv2.imshow("Original", img)
cv2.imshow("enhanced", enhanced)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite("ImgCreadas/elfEnhanced.jpg", enhanced)