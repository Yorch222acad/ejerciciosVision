"""
Tratamiento de una imagen modelo "ElefanteGray".
- Aumentar brillo
- Disminuir brillo
- Realizar Contraste
"""

from PIL import Image
import numpy as np

#===================================================================

img = Image.open("ImgOriginales/ElefanteGray.jpg")
MimgBr = np.array(img)
MimgDrk = np.array(img)
MimgCnt = np.array(img)
sY, sX = MimgBr.shape
b = 50
bCnt = 0
Alf = 2
sx = 0
sy = 0
while sx < sX:
    while sy < sY:
        val = int(MimgBr[sy][sx])
        valCnt = int((Alf*val)+bCnt)
        if val+b < 255:
            MimgBr[sy][sx] = val+b
        else:
            MimgBr[sy][sx] = 255
        #---------------------------------
        if val-b > 0:
            MimgDrk[sy][sx] = val-b
        else:
            MimgDrk[sy][sx] = 0          
        #---------------------------------
        if valCnt < 255:
            MimgCnt[sy][sx] = valCnt
        else:
            MimgCnt[sy][sx] = 255     
        sy+=1    
    sy=0
    sx+=1

#===================================================================

imgBr = Image.fromarray(MimgBr)
imgDrk = Image.fromarray(MimgDrk)
imgCnt = Image.fromarray(MimgCnt)
img.show()
imgBr.show()
imgDrk.show()
imgCnt.show()
imgBr.save("ImgCreadas/ElefanteGray_Br.jpg")
imgDrk.save("ImgCreadas/ElefanteGray_Drk.jpg")
imgCnt.save("ImgCreadas/ElefanteGray_Cnt.jpg")