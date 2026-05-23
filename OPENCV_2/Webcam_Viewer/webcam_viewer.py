import cv2


# OPEN WEBCAM

cap = cv2.VideoCapture(0)

# CHECK CAMERA

if not cap.isOpened():
    print("Cannot open camera")
    exit()

# START LOOP

while True:

    #READ FRAME FROM webcame
    ret , frame = cap.read()
    if not ret :
        print("Failed to grab frame")
        break

    # Show frame

    cv2.imshow("Webcam", frame)

    # Press ESC to exit
    if cv2.waitKey(1) == 27:
        break

# RELEASE CAMERA

cap.release()
cv2.destroyAllWindows()
