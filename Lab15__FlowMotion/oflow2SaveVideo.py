import cv2
import numpy as np
import os

folder = 'Frames/'

frames = sorted([f for f in os.listdir(folder) if f.endswith(('.png', '.jpg', '.jpeg'))])
frame1 = cv2.imread(os.path.join(folder, frames[0]))

prv = cv2.cvtColor(frame1, cv2.COLOR_BGR2GRAY)

hsv = np.zeros_like(frame1)
hsv[..., 1] = 255  # saturación máxima para visualizar mejor

# Definir color para los rectángulos (BGR)
# Azul: (255, 0, 0), Verde: (0, 255, 0), Rojo: (0, 0, 255), etc.
color = (0, 255, 0)  # Verde

for frame_name in frames:
    frame2 = cv2.imread(os.path.join(folder, frame_name))
    if frame2 is None:
        continue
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

    # En esta sección se capturan los puntos con movimiento significativo,
    # utilizar estos puntos para dibujar rectángulos de forma más optimizada.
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
            # Rectángulo de 15x15 píxeles centrado en (a, b)
            pt1 = (x, y)      # esquina superior izquierda
            pt2 = (int(x+fx), int(y+fy))      # esquina inferior derecha
            vis = cv2.rectangle(vis, pt1, pt2, color, 2)

    cv2.imshow('Farneback (dense) - Vectors', vis)

    prv = nxt
    if cv2.waitKey(1) & 0xFF == 27:
        break

cv2.destroyAllWindows()