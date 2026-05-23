import cv2 as cv

cap = cv.VideoCapture(0)

out = cv.VideoWriter('output.avi',cv.VideoWriter_fourcc(*'XVID'),20.0,(640,480))

while True:
    ret , frame = cap.read()
    gray = cv.cvtColor(frame,cv.COLOR_BGR2GRAY)
    cv.imshow('frame',gray)
    out.write(frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv.destroyAllWindows()