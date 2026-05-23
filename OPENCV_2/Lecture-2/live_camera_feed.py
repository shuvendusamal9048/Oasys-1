import cv2 
from ultralytics import YOLO 

model = YOLO('yolov8n.pt')

cap = cv2.VideoCapture(0)

while True :
    ret , frame = cap.read()
    results = model(frame)
    anotated_frame = results[0].plot()
    cv2.imshow('Live Camera Feed', anotated_frame)
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()