import cv2

# ====================================
# START CAMERA
# ====================================

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # ====================================
    # DRAW RECTANGLE
    # ====================================

    cv2.rectangle(
        frame,
        (100, 100),      # Top-left corner
        (500, 500),      # Bottom-right corner
        (0, 255, 0),     # Color (Green)
        3                 # Thickness
    )

    # ====================================
    # DRAW CIRCLE
    # ====================================

    cv2.circle(
        frame,
        (500, 200),      # Center
        50,              # Radius
        (255, 0, 0),     # Blue color
        3
    )

    # ====================================
    # DRAW LINE
    # ====================================

    cv2.line(
        frame,
        (50, 50),
        (600, 400),
        (0, 0, 255),     # Red
        2
    )

    # ====================================
    # ADD TEXT
    # ====================================

    cv2.putText(
        frame,
        "OpenCV Basics",
        (150, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    # ====================================
    # SHOW WINDOW
    # ====================================

    cv2.imshow("Drawing Shapes", frame)

    # ESC key
    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()