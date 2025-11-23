import cv2
import numpy as np

cap = cv2.VideoCapture(0)  # o 0 para webcam

# 1) Tomamos el primer frame y detectamos esquinas
ret, old_frame = cap.read()
if not ret:
    raise RuntimeError("No se pudo leer el video.")
old_gray = cv2.cvtColor(old_frame, cv2.COLOR_BGR2GRAY)

# Shi–Tomasi: buenos puntos para seguir
p0 = cv2.goodFeaturesToTrack(old_gray,
                             maxCorners=500,
                             qualityLevel=0.01,
                             minDistance=7,
                             blockSize=7)

# Parámetros de LK piramidal
lk_params = dict(winSize=(21, 21),
                 maxLevel=3,
                 criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 0.01))

# Colores para visualizar trayectorias
color = np.random.randint(0, 255, (500, 3))
mask = np.zeros_like(old_frame)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # 2) Optical Flow con LK piramidal
    p1, st, err = cv2.calcOpticalFlowPyrLK(old_gray, frame_gray, p0, None, **lk_params)

    if p1 is None:
        # Re-detectar puntos si se pierden todos
        p0 = cv2.goodFeaturesToTrack(frame_gray, 500, 0.01, 7, blockSize=7)
        old_gray = frame_gray.copy()
        mask = np.zeros_like(frame)
        continue

    # Filtrar sólo los puntos “buenos”
    good_new = p1[st == 1]
    good_old = p0[st == 1]

    # 3) Dibujar vectores de flujo
    for i, (new, old) in enumerate(zip(good_new, good_old)):
        a, b = new.ravel().astype(int)
        c, d = old.ravel().astype(int)
        mask = cv2.line(mask, (a, b), (c, d), color[i % len(color)].tolist(), 2)
        frame = cv2.circle(frame, (a, b), 3, color[i % len(color)].tolist(), -1)

    img = cv2.add(frame, mask)
    cv2.imshow('LK Pyramidal (sparse)', img)

    # 4) Preparar siguiente iteración
    old_gray = frame_gray.copy()
    p0 = good_new.reshape(-1, 1, 2)

    key = cv2.waitKey(1) & 0xFF
    if key == 27:   # ESC
        break
    elif key == ord('r'):
        # Re-detectar puntos manualmente
        p0 = cv2.goodFeaturesToTrack(old_gray, 500, 0.01, 7, blockSize=7)
        mask = np.zeros_like(frame)

cap.release()
cv2.destroyAllWindows()