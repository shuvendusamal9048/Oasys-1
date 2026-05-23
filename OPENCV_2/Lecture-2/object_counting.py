import cv2 
from ultralytics import YOLO
import numpy


model = YOLO('yolov8n.pt')

cap = cv2.VideoCapture('Screen Recording 2026-05-21 160958.mp4')

unique_ids = set()

while True :
    ret , frame = cap.read()
    if not ret:
        break

    results = model.track(frame , classes = [57],persist=True,verbose=False)

    anotated_frame = results[0].plot()

    if results[0].boxes.id is not None:
        ids = results[0].boxes.id.cpu().numpy()
        for id in ids :
            unique_ids.add(id)
        

    cv2.putText(anotated_frame, f"Unique Objects: {len(unique_ids)}", (10,30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    cv2.imshow('Object Counting', anotated_frame)

    if cv2.waitKey(1) == ord('q'):
        break