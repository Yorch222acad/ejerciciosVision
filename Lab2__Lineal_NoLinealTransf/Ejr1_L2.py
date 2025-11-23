"""
Contrastado de imagen "manzana"
"""

import numpy as np
from PIL import Image

img = Image.open("ImgOriginales/Manzana.jpg")
print("Features of original image")
print(img.format)
print(img.size)
print(img.mode)

#===================================================================

Mimg_Or = np.array(img)
Mimg_Cnt = np.array(img)
sY, sX = Mimg_Or.shape
b = 10
Alf = 2.5
print (sX)
print (sY)
sx = 0
sy = 0
print("")
print("Matriz original")
print(Mimg_Or)
while sx < sX:
    while sy < sY:
        val = int(Mimg_Cnt[sy][sx])
        if Alf*val+b < 255:
            new_val_c = Alf*val+b
            Mimg_Cnt[sy][sx] = min(int(new_val_c), 255)  # límite en 255
        else:
            Mimg_Cnt[sy][sx] = 255        
        sy+=1
    sy=0
    sx+=1

#===================================================================

print("Matriz Contrastada")
print(Mimg_Cnt)
ImgCnt = Image.fromarray(Mimg_Cnt)
ImgCnt.show()
ImgCnt.save("ImgCreadas/ManzanaCnt.jpg")