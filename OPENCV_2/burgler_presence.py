import cv2

cap = cv2.VideoCapture(0)

img = []
gap = 5
count = 0

while True :
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    img.append(gray)

    if len(img) > gap + 1:
        img.pop(0)

    
    cv2.putText(frame,f"Frame count :{count}", (10,30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    if len(img) == gap + 1:
        diff = cv2.absdiff(img[0], img[-1])
        _,thresh = cv2.threshold(diff, 30, 255, cv2.THRESH_BINARY)


        contours , _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        for c in contours:
            if cv2.contourArea(c) < 5000:
                continue

            x,y,w,h = cv2.boundingRect(c)
            cv2.rectangle(img[-1], (x,y), (x+w, y+h), (0,0,255), 2)

            motion = any(cv2.contourArea(c) > 5000 for c in contours)


            if motion :
                cv2.putText(img[-1], "Motion Detected", (10,60), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)
    

                cv2.imshow('Motion Detection', img[-1])
                count += 1

                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break

cap.release()
cv2.destroyAllWindows()