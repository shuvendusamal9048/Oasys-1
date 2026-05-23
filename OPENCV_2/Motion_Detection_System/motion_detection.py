import cv2

# ====================================
# START CAMERA
# ====================================

cap = cv2.VideoCapture(0)

# ====================================
# READ FIRST FRAME
# ====================================

ret, first_frame = cap.read()

if not ret:
    print("Cannot access camera")
    exit()

# ====================================
# PREPROCESS FIRST FRAME
# ====================================

first_gray = cv2.cvtColor(
    first_frame,
    cv2.COLOR_BGR2GRAY
)

first_gray = cv2.GaussianBlur(
    first_gray,
    (21, 21),
    0
)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # ====================================
    # CONVERT TO GRAYSCALE
    # ====================================

    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    # ====================================
    # APPLY BLUR
    # ====================================

    gray = cv2.GaussianBlur(
        gray,
        (21, 21),
        0
    )

    # ====================================
    # FRAME DIFFERENCE
    # ====================================

    diff = cv2.absdiff(
        first_gray,
        gray
    )

    # ====================================
    # THRESHOLD
    # ====================================

    _, thresh = cv2.threshold(
        diff,
        25,
        255,
        cv2.THRESH_BINARY
    )

    # ====================================
    # FIND CONTOURS
    # ====================================

    contours, _ = cv2.findContours(
        thresh,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # ====================================
    # DRAW MOVEMENT BOXES
    # ====================================

    for contour in contours:

        area = cv2.contourArea(contour)

        # Ignore tiny movement
        if area < 1000:
            continue

        x, y, w, h = cv2.boundingRect(contour)

        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            "Motion Detected",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 0, 255),
            2
        )

    # ====================================
    # SHOW WINDOWS
    # ====================================

    cv2.imshow("Original", frame)

    cv2.imshow("Difference", diff)

    cv2.imshow("Threshold", thresh)

    # ESC key
    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()