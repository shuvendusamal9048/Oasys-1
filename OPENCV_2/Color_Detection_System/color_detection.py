import cv2
import numpy as np

# ====================================
# START CAMERA
# ====================================

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # ====================================
    # CONVERT BGR TO HSV
    # ====================================

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # ====================================
    # DEFINE BLUE COLOR RANGE
    # ====================================

    lower_blue = np.array([100, 150, 50])
    upper_blue = np.array([140, 255, 255])

    # ====================================
    # CREATE MASK
    # ====================================

    mask = cv2.inRange(
        hsv,
        lower_blue,
        upper_blue
    )

    # ====================================
    # APPLY MASK
    # ====================================

    result = cv2.bitwise_and(
        frame,
        frame,
        mask=mask
    )

    # ====================================
    # SHOW WINDOWS
    # ====================================

    cv2.imshow("Original", frame)

    cv2.imshow("Mask", mask)

    cv2.imshow("Detected Color", result)

    # ESC key
    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()