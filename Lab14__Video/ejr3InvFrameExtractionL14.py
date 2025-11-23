import cv2
import os

folder = 'Frames/'

frames = sorted([f for f in os.listdir(folder) if f.endswith(('.png', '.jpg', '.jpeg'))], reverse=True)

first_frame = cv2.imread(os.path.join(folder, frames[137]))
height, width, _ = first_frame.shape

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('VidCreados/InvVideo.mp4', fourcc, 30.0, (width, height))

for frame_name in frames:
    frame = cv2.imread(os.path.join(folder, frame_name))
    out.write(frame)

out.release()