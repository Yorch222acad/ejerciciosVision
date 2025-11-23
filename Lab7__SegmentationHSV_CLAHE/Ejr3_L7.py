import cv2

gray = cv2.imread("ImgOriginales/ElefanteGray.jpg", cv2.IMREAD_GRAYSCALE)

# Normalize to improve dynamic range
gray_norm = cv2.normalize(gray, None, 0, 255, cv2.NORM_MINMAX)

# Apply pseudocolor or change CMAP
cmaps = [
    cv2.COLORMAP_JET,
    cv2.COLORMAP_TURBO,
    cv2.COLORMAP_INFERNO,
    cv2.COLORMAP_VIRIDIS
]

for i, cm in enumerate(cmaps, 1):
    pseudo = cv2.applyColorMap(gray_norm, cm)
    cv2.imwrite(f"ImgCreadas/elfGray_psdColor_{i}.jpg", pseudo)