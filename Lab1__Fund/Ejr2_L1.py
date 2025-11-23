"""
Crea 3 imágenes a traves de matrices
- Randómica
- Negra con diagonales blancas
- Blanca con diagonales negras
"""

import numpy as np
from PIL import Image

Imgsize = 500
matA = np.random.randint(0, 255, (Imgsize,Imgsize), dtype=np.uint8)
print(matA)
# Crea una matriz randómica
matB = [[0 for _ in range(Imgsize)] for _ in range(Imgsize)]
# Crea una matriz de 0 (negra)
matC = [[255 for _ in range(Imgsize)] for _ in range(Imgsize)]
# Crea una matriz de 255 (blanca)

#===================================================================

i = 0
while i<Imgsize:
    matB[i][i] = 255
    matB[i][Imgsize-1-i] = 255
    i+=1
# Diagonal principal y secundaria blancas en matriz negra
i = 0
while i<Imgsize:
    matC[i][i] = 0
    matC[i][Imgsize-1-i] = 0
    i+=1
# Diagonal principal y secundaria negras en matriz blanca

#===================================================================

matB = np.array(matB, dtype=np.uint8)
print (matB)
matC = np.array(matC, dtype=np.uint8)
print (matC)
# Volver array las matrices
img1 = Image.fromarray(matA)
img2 = Image.fromarray(matB)
img3 = Image.fromarray(matC)
# Del array volverlo imagen
img1.save("ImgCreadas/Random.png")
img2.save("ImgCreadas/BlackWhite_Diagonals.png")
img3.save("ImgCreadas/White_BlackDiagonals.png")
# Guardar imagen
img1.show()
img2.show()
img3.show()
# Mostrar la imagen