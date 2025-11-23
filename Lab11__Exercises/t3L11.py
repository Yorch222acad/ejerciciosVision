# Importar
import cv2
import numpy as np
#--------------------------------------------------------------------------------
img = cv2.imread("ImgOriginales/PlatoConFrutas.jpg")
assert img is not None, "file could not be read, check with os.path.exists()"

# Resize
width = 600
#-----------------------
h, w = img.shape[:2]
ratio = width / w
height = int(h * ratio)
#-----------------------
img = cv2.resize(img, (width,height)) # Resize

hsv = cv2.cvtColor(img,cv2.COLOR_BGR2HSV)

#=========================================================================================

lowWhite, highWhite = (0,0,254), (179,40,255)
lowBlue, highBlue = (100,50,0), (150,230,255)

mWhite = cv2.inRange(hsv, np.array(lowWhite), np.array(highWhite))
mBlue = cv2.inRange(hsv, np.array(lowBlue), np.array(highBlue))
mask = cv2.bitwise_or(mWhite,mBlue)

kernel = np.ones((5,5), np.uint8)
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)

mask_inv = cv2.bitwise_not(mask)
result = cv2.bitwise_and(img, img, mask=mask_inv)


#=========================================================================================

# Mostrar imágenes

# --- Condición 1: HSV de un pixel fijo ---
# Coordenadas del pixel (x, y)
pixel_x, pixel_y = 100, 100  # Cambia estos valores según lo que desees
hsv_value = hsv[pixel_y, pixel_x]
print(f"HSV en ({pixel_x},{pixel_y}): {hsv_value}")

# --- Condición 2: HSV al hacer clic en la imagen ---
def show_hsv_on_click(event, x, y, flags, param):
	if event == cv2.EVENT_LBUTTONDOWN:
		hsv_pixel = hsv[y, x]
		print(f"HSV en clic ({x},{y}): {hsv_pixel}")

cv2.imshow("Original", img)
cv2.setMouseCallback("Mask", show_hsv_on_click)
cv2.imshow("Mask", result)
cv2.waitKey(0)
cv2.destroyAllWindows()