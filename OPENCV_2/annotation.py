import cv2
import numpy as np

canvas = np.zeros((512,512,3), dtype=np.uint8)


cv2.line(canvas, (0,0), (512,512), (255,0,0), 5)
cv2.rectangle(canvas, (348,0), (510,128), (0,255,0), -1)
cv2.putText(canvas, 'OPENCV', (10,500), cv2.FONT_HERSHEY_SIMPLEX, 4, (255,255,255), 5)

cv2.imshow('canvas', canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()

