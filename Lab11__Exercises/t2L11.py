# Importar
import numpy as np
import cv2
#-----------------
img = cv2.imread("ImgOriginales\Monalisa.jpg", cv2.IMREAD_GRAYSCALE)
assert img is not None, "file could not be read, check with os.path.exists()"

#==============================================================

KedDct = np.array([    # Kernel Edge Detection
[-1,-1,-1],
[-1,8,-1],
[-1,-1,-1]  
])
Ksh = np.array([    # Kernel Sharpening
[0,-1,0],
[-1,5,-1],
[0,-1,0]  
])
Ksm = np.array([    # Kernel Smooth
[1,1,1],
[1,1,1],
[1,1,1]])
Ksm = (1/9)*Ksm

MimgSh = cv2.filter2D(img, 8, Ksh)
MimgSm = cv2.filter2D(MimgSh, 8, Ksm)
MimgEdDct = cv2.filter2D(MimgSm, 8, KedDct)
MimgEdfOnly = cv2.filter2D(img, 8, KedDct)


# Aumentar/Reducir determinado brillo a determinado thershoold
sY, sX = MimgEdDct.shape
T = 35
Brt = 40
Drk = 30
sx = 0
sy = 0
while sx < sX:
    while sy < sY:
        val1 = int(MimgEdDct[sy][sx])
        val2 = int(MimgEdfOnly[sy][sx])
        if val1 <= T and (val1-Drk > 0):
            MimgEdDct[sy][sx] = val1-Drk
        elif val1 >= T and (val1+Brt < 255):
            MimgEdDct[sy][sx] = val1+Brt   
        #--------------------------------------
        if val2 <= T and (val2-Drk > 0):
            MimgEdfOnly[sy][sx] = val2-Drk
        elif val2 >= T and (val2+Brt < 255):
            MimgEdfOnly[sy][sx] = val2+Brt   
        sy+=1
    sy=0
    sx+=1

#==============================================================

# Mostrar imágenes
cv2.imshow("Original", img)
cv2.imshow("Sharp", MimgSh)
cv2.imshow("Smooth after sharp", MimgSm)
cv2.imshow("Edge after smooth", MimgEdDct)
cv2.imshow("Edge only", MimgEdfOnly)
cv2.waitKey(0)
cv2.destroyAllWindows()