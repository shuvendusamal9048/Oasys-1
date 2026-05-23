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
    # CONVERT TO HSV
    # ====================================

    hsv = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2HSV
    )

    # ====================================
    # BLUE COLOR RANGE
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
    # FIND CONTOURS
    # ====================================

    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # ====================================
    # LOOP THROUGH CONTOURS
    # ====================================

    for contour in contours:

        # Area of contour
        area = cv2.contourArea(contour)

        # Ignore small noise
        if area > 1000:

            # ====================================
            # BOUNDING RECTANGLE
            # ====================================

            x, y, w, h = cv2.boundingRect(contour)

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

            # ====================================
            # CENTER POINT
            # ====================================

            center_x = x + w // 2
            center_y = y + h // 2

            cv2.circle(
                frame,
                (center_x, center_y),
                5,
                (0, 0, 255),
                -1
            )

            # ====================================
            # SHOW COORDINATES
            # ====================================

            text = f"X:{center_x} Y:{center_y}"

            cv2.putText(
                frame,
                text,
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2
            )

    # ====================================
    # SHOW WINDOWS
    # ====================================

    cv2.imshow("Original", frame)

    cv2.imshow("Mask", mask)

    # ESC key
    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()