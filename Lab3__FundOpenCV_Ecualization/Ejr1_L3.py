"""
Tratamiento 2 de una imagen modelo "Manzana".
Nuevos usos de la librería cv2
- Redimensionar
- Rotación
- Volverlo borroso
"""

import cv2

img = cv2.imread("ImgOriginales/Manzana.jpg", 1) # Load image (0=grayscale, 1=color)
cv2.imshow("Image", img)
cv2.waitKey(0) # Waits until key is pressed
cv2.destroyAllWindows() # Cierra las ventanas

print("Shape:", img.shape) # (height, widht, channels)

resized = cv2.resize(img, (300,200)) # Resize
rotated = cv2.rotate(resized,cv2.ROTATE_90_CLOCKWISE) # Rotate
blurred = cv2.GaussianBlur(resized, (7,7),0) # Blur/Borroso
#                                  (kernel)

cv2.imshow("Resized", resized)
cv2.imshow("Rotated", rotated)
cv2.imshow("Blurred", blurred)
cv2.waitKey(0)