import cv2
import numpy as np

print("Membuat video test sederhana...")
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('video_test.mp4', fourcc, 30, (640, 480))
for i in range(150):
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    warna = (i * 8 % 255, i * 4 % 255, i * 2 % 255)
    cv2.circle(frame, (i*4, 240), 50, warna, -1)
    cv2.putText(frame, f'Frame {i}', (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)
    out.write(frame)
out.release()
print("✅ video_test.mp4 selesai dibuat.")