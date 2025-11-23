

import numpy as np
from PIL import Image

img = Image.open("ImgOriginales/Lenna.png")
gray_img = img.convert("L") # L convert to a gray scale
gray_img.save("ImgCreadas/LenaGray.png")

#==============================================================

img = Image.open("ImgCreadas/LenaGray.png")
Mimg_Or = np.array(img)
Mimg_BT = np.array(img)
Mimg_Lg = np.array(img)
Mimg_Gm = np.array(img)
Mimg_Ng = np.array(img)

Rmax = 255     # Máximo valor de la imagen
c = int(255 / np.log(1 + Rmax))  # Constante de normalización

dY, dX = Mimg_Or.shape
T = 125
y = 2  # brighter = 1 < y < 1 = darker
L = 256
sx = 0
sy = 0

while sx < dX:
    while sy < dY:
        val = int(Mimg_Or[sy][sx])
        valLg = int(c*np.log(1+val))
        valGm = int(c*val^y)
        valNg = int(L-1-val)
        #---------------------------
        if val <= T:
            Mimg_BT[sy][sx] = 0
        else:
            Mimg_BT[sy][sx] = 255
        #---------------------------
        if valLg >= 0 and valLg <= 255:
            Mimg_Lg[sy][sx] = valLg
        elif valLg > 255:
            Mimg_Lg[sy][sx] = 255
        else:
            Mimg_Lg[sy][sx] = 0
        #---------------------------
        if valGm >= 0 and valGm <= 255:
            Mimg_Gm[sy][sx] = valGm
        elif valGm > 255:
            Mimg_Gm[sy][sx] = 255
        else:
            Mimg_Gm[sy][sx] = 0
        #---------------------------
        if valNg >= 0 and valNg <= 255:
            Mimg_Ng[sy][sx] = valNg
        elif valNg > 255:
            Mimg_Ng[sy][sx] = 255
        else:
            Mimg_Ng[sy][sx] = 0
        #---------------------------
        sy+=1
    sy=0
    sx+=1

#==============================================================

print("Matriz original")
print(Mimg_Or)
print("Matriz Binary Treshold")
print(Mimg_BT)
print("Matriz Logaritmic")
print(Mimg_Lg)
print("Matriz Gamma")
print(Mimg_Gm)
print("Matriz Negative")
print(Mimg_Ng)

imgBT = Image.fromarray(Mimg_BT)
imgLg = Image.fromarray(Mimg_Lg)
imgGm = Image.fromarray(Mimg_Gm)
imgNg = Image.fromarray(Mimg_Ng)

imgBT.show()
imgLg.show()
imgGm.show()
imgNg.show()

imgBT.save("ImgCreadas/LenaGray_BinaryTreshold.png")
imgLg.save("ImgCreadas/LenaGray_Logaritmic.png")
imgGm.save("ImgCreadas/LenaGray_Gamma.png")
imgNg.save("ImgCreadas/LenaGray_Negative.png")