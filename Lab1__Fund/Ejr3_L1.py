"""
Tratamiento de una imagen modelo "Lena".
Nuevos usos de librería PIL
- Brillo
- Contraste
- Binarización
"""

import numpy as np
from PIL import Image

img = Image.open("ImgOriginales/Lenna.png")
print("Features of original image")
print(img.format)
print(img.size)
print(img.mode, "\n")
img.show()
# Obtener datos de la imagen y mostrarla

gray_img = img.convert("L") # L convert to a gray scale
print("Features of gray_scale image")
print(gray_img.format)
print(gray_img.size)
print(gray_img.mode, "\n")
gray_img.show()
gray_img.save("ImgCreadas/LenaGray.png")
# Convertiral a grayscale, mostrar datos y guardarla

#==============================================================

img = Image.open("ImgCreadas/LenaGray.png")
Mimg_Or = np.array(img)
Mimg_Br = np.array(img)
Mimg_Cnt = np.array(img)
Mimg_BT = np.array(img)
#-------------------------------------
print(Mimg_Br.size)
sY, sX = Mimg_Or.shape
b = 120
Alf = 2
T = 140
print (sX)
print (sY)
sx = 0
sy = 0

while sx < sX:
    while sy < sY:
        val = int(Mimg_Br[sy][sx])
        if val+b < 255:
            Mimg_Br[sy][sx] = val+b
        else:
            Mimg_Br[sy][sx] = 255
        #---------------------------
        if Alf*val < 255:
            new_val_c = Alf * val
            Mimg_Cnt[sy][sx] = min(int(new_val_c), 255)  # límite en 255
        else:
            Mimg_Cnt[sy][sx] = 255
        #---------------------------
        if val <= T:
            Mimg_BT[sy][sx] = 0
        else:
            Mimg_BT[sy][sx] = 255   
        sy+=1
    sy=0
    sx+=1

#==============================================================

print("Matriz original")
print(Mimg_Or)
print("Matriz brillosa")
print(Mimg_Br)
print("Matriz Contrastada")
print(Mimg_Cnt)
print("Matriz Binary Treshold")
print(Mimg_BT)

imgBr = Image.fromarray(Mimg_Br)
imgCnt = Image.fromarray(Mimg_Cnt)
imgBT = Image.fromarray(Mimg_BT)

imgBr.show()
imgCnt.show()
imgBT.show()

imgBr.save("ImgCreadas/LenaGray_Bright.png")
imgCnt.save("ImgCreadas/LenaGray_Contrast.png")
imgBT.save("ImgCreadas/LenaGray_BinaryTreshold.png")