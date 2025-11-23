"""
Implementa filtros de detección de bordes mediante librería cv2
-----------------------------------------
Filtros
- Sobel
- Canny
"""

import numpy as np
from PIL import Image
import cv2

#==============================================================

img = Image.open("ImgCreadas/LenaGray.png")
Mimg_Or = np.array(img)

ksize = 3
dx = 1
dy = 0
MimgSbl1 = cv2.Sobel(Mimg_Or, cv2.CV_64F, dx, dy, ksize)
dx = 0
dy = 1
MimgSbl2 = cv2.Sobel(Mimg_Or, cv2.CV_64F, dx, dy, ksize)
#-----------------------------------------------------------
umbral1 = 100
umbral2 = 200
MimgCny = cv2.Canny(Mimg_Or, umbral1, umbral2)

#==============================================================

imgSbl1 = Image.fromarray(MimgSbl1)
imgSbl2 = Image.fromarray(MimgSbl2)
imgCny = Image.fromarray(MimgCny)

imgSbl1.show()
imgSbl2.show()
imgCny.show()