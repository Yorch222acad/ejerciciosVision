import cv2

cap = cv2.VideoCapture('VidOriginales/Video.mp4')
frame_id = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imwrite(f'Frames/frame_{frame_id:04d}.png', frame)
    frame_id += 1

cap.release()
cv2.destroyAllWindows()