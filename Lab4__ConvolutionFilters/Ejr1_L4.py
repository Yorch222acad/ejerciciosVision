"""
Flipeo de una matriz. Sin terminar__
"""

import numpy as np
from PIL import Image

img = Image.open("ImgOriginales/Lenna.png")
gray_img = img.convert("L") # L convert to a gray scale
gray_img.save("ImgCreadas/LenaGray.png")

#==============================================================

img = Image.open("ImgCreadas/LenaGray.png")

n = 5   # Tamaño matriz
r = 2
CoX = 1   # Coordenada origen x
CoY = 1   # Coordenada origen y
CiX = 1   # Coordenada iteradora x
CiY = 1   # Coordenada iteradora y
M = np.zeros((n, n))

for i in range ((n-1)*4):
    Nm = (n-1*2)    # Número de movimientos
    CiX = CoX
    CiY = CoY
    while Nm>0:
        while CiX==1 and CiX<n and Nm>0:
            CiX+=1
        while CiX<CiY and CiY<n and Nm>0:
            CiY+=1
        while CiX==n and CiX>1 and Nm>0:
            CiX-=1
        while CiX<CiY and CiY>1 and Nm>0:
            CiY-=1
    M[CiX][CiY] = M[CoX][CoY]
    if CoX==1 and CoX<n:
        CoX+=1
    elif CoX<CoY and CoY<n:
        CoY+=1
    elif CiX==n and CiX>1:
        CiX-=1
    else: 
        CiY-=1

#
#
#
#
    

    

    

