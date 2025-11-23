import cv2
import numpy as np

cap = cv2.VideoCapture(0)  # o 0

ret, frame1 = cap.read()
if not ret:
    raise RuntimeError("No se pudo leer el video.")
prv = cv2.cvtColor(frame1, cv2.COLOR_BGR2GRAY)

hsv = np.zeros_like(frame1)
hsv[..., 1] = 255  # saturación máxima para visualizar mejor

while True:
    ret, frame2 = cap.read()
    if not ret:
        break
    nxt = cv2.cvtColor(frame2, cv2.COLOR_BGR2GRAY)

    flow = cv2.calcOpticalFlowFarneback(
        prv, nxt, None,
        pyr_scale=0.5,     # factor de escala entre niveles de pirámide
        levels=3,          # niveles de pirámide
        winsize=15,        # ventana de promedio polinómico
        iterations=3,      # iteraciones por nivel
        poly_n=5,          # tamaño del vecindario para el modelo polinómico
        poly_sigma=1.2,    # sigma del Gaussiano
        flags=0
    )

    mag, ang = cv2.cartToPolar(flow[..., 0], flow[..., 1])
    hsv[..., 0] = ang * 180 / np.pi / 2         # dirección → tono
    hsv[..., 2] = cv2.normalize(mag, None, 0, 255, cv2.NORM_MINMAX)  # magnitud → valor
    rgb = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    cv2.imshow('Farneback (dense) - HSV', rgb)

    # opcional: superponer rejilla de vectores
    # (submuestreo para no dibujar demasiados)
    step = 16
    vis = frame2.copy()
    for y in range(0, vis.shape[0], step):
        for x in range(0, vis.shape[1], step):
            fx, fy = flow[y, x].astype(np.float32)
            cv2.line(vis, (x, y), (int(x+fx), int(y+fy)), (0, 255, 0), 1)
            cv2.circle(vis, (x, y), 1, (0, 0, 255), -1)

    cv2.imshow('Farneback (dense) - Vectors', vis)

    prv = nxt
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()