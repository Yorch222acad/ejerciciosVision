"""
Establece 3 Kernels y los implementa como filtro en imagen objetivo: "Lena"
------------------------------------------------------------------------
Kernels
- Smooth
- Edge detection
- Sharpening
"""

import numpy as np
from PIL import Image
import cv2

#==============================================================

img = Image.open("ImgCreadas/LenaGray.png")
Mimg_Or = np.array(img)

Ksm = np.array([    # Kernel Smooth
[1,1,1],
[1,1,1],
[1,1,1]])
Ksm = (1/9)*Ksm
#----------------------
KedDct = np.array([    # Kernel Edge Detection
[-1,-1,-1],
[-1,8,-1],
[-1,-1,-1]  
])
#----------------------
Ksh = np.array([    # Kernel Sharpening
[0,-1,0],
[-1,5,-1],
[0,-1,0]  
])

#==============================================================

MimgSm = cv2.filter2D(Mimg_Or, 8, Ksm)
MimgEdDct = cv2.filter2D(Mimg_Or, 8, KedDct)
MimgSh = cv2.filter2D(Mimg_Or, 8, Ksh)

imgSm = Image.fromarray(MimgSm)
imgEdDct = Image.fromarray(MimgEdDct)
imgSh = Image.fromarray(MimgSh)

img.show()
imgSm.show()
imgEdDct.show()
imgSh.show()

imgSm.save("ImgCreadas/LenaGray_Smooth.png")
imgEdDct.save("ImgCreadas/LenaGray_EdgeDetection.png")
imgSh.save("ImgCreadas/LenaGray_Sharpening.png")