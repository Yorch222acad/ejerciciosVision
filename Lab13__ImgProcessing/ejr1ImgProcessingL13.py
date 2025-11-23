# Importaciones
import cv2 
import numpy as np
#--------------------------------------------------------------------------------
img = cv2.imread('ImgOriginales\PanelDeFrutas.jpg')
assert img is not None, "file could not be read, check with os.path.exists()"

#================================================================================

# Recorte de imagen
alto, ancho = img.shape[:2]
print(f"Dimensiones de la imagen original: Ancho={ancho}, Alto={alto}")
Ix = 0
Fx = 1038
Iy = 65
Fy = 582
imgR = img[Iy:Fy, Ix:Fx] #[Y_inicio : Y_fin, X_inicio : X_fin]

# cv2.imshow('Imagen Original', img)
# cv2.imshow('Imagen Recortada', imgR)

# cv2.waitKey(0) 
# cv2.destroyAllWindows()

#================================================================================

# imgRg = cv2.cvtColor(imgR, cv2.COLOR_BGR2GRAY)
# cv2.imshow('Imagen Recortada en Gris', imgRg)
# cv2.waitKey(0)
imgHSV = cv2.cvtColor(imgR,cv2.COLOR_BGR2HSV)

lowBlack, highBlack = (0,0,0), (179,255,30)

mBlack = cv2.inRange(imgHSV, np.array(lowBlack), np.array(highBlack))
kernel = np.ones((5,5), np.uint8)
mask = cv2.morphologyEx(mBlack, cv2.MORPH_CLOSE, kernel)

# Aplicar máscara sobre imgR: lo que está en la máscara se vuelve blanco
result = cv2.bitwise_or(imgR, imgR, mask=mask)

cv2.imshow('Prueba', result)
cv2.waitKey(0)