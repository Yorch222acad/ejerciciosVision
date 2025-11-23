# Importar
import cv2
import numpy as np
#--------------------------------------------------------------------------------
img = cv2.imread("ImgOriginales/AstrosEspacio.jpg", cv2.IMREAD_GRAYSCALE)
assert img is not None, "file could not be read, check with os.path.exists()"

#=========================================================================================

# Resize
width = 600
#-----------------------
h, w = img.shape[:2]
ratio = width / w
height = int(h * ratio)
#-----------------------
img = cv2.resize(img, (width,height)) # Resize

#=========================================================================================

# Algoritmos morfológicos
kernel = np.ones((5,5),np.uint8)
opening = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel)
erosion = cv2.erode(opening,kernel,iterations = 1)

# Aumentar/Reducir determinado brillo a determinado thershoold
sY, sX = erosion.shape
T = 100
Brt = 30
Drk = 30
sx = 0
sy = 0
while sx < sX:
    while sy < sY:
        val = int(erosion[sy][sx])
        if val <= T and (val-Drk > 0):
            erosion[sy][sx] = val-Drk
        elif val >= T and (val+Brt < 255):
            erosion[sy][sx] = val+Brt   
        sy+=1
    sy=0
    sx+=1

#=========================================================================================

# Mostrar imágenes
cv2.imshow("Original", img)
cv2.imshow("Erosion after opening", erosion)
cv2.waitKey(0)
cv2.destroyAllWindows()