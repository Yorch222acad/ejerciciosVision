"""
Simulación de los datos de una imagen
"""

import numpy as np
import pandas as pd
# Install dependencies
# pip install numpy pandas pillow

arr = np.array([[1,2,3],[1,2,3],[1,2,3]])
print(arr.shape)
print(arr.dtype)
print(arr)
# Solo crea un array

data = ["img.jpeg", "img2.jpeg", "img3.jpeg"]
data_dict={
    "filename":data,
    "width":[640, 800, 1024],
    "height":[480, 600, 768]
}
df1 = pd.DataFrame(data)
df2 = pd.DataFrame(data_dict)
print(df1)
print(df2)
# Simula los datos de una imagen