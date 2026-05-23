import cv2

# ====================================
# GLOBAL VARIABLES
# ====================================

mouse_x = 0
mouse_y = 0

# ====================================
# MOUSE CALLBACK FUNCTION
# ====================================

def mouse_move(event, x, y, flags, param):

    global mouse_x, mouse_y

    # If mouse moves
    if event == cv2.EVENT_MOUSEMOVE:

        mouse_x = x
        mouse_y = y

# ====================================
# START WEBCAM
# ====================================

cap = cv2.VideoCapture(0)

# Create window
cv2.namedWindow("Mouse Coordinates")

# Attach mouse callback
cv2.setMouseCallback(
    "Mouse Coordinates",
    mouse_move
)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # ====================================
    # SHOW COORDINATES
    # ====================================

    text = f"X: {mouse_x}  Y: {mouse_y}"

    cv2.putText(
        frame,
        text,
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # Draw circle on mouse position
    cv2.circle(
        frame,
        (mouse_x, mouse_y),
        5,
        (0, 0, 255),
        -1
    )

    cv2.imshow("Mouse Coordinates", frame)

    # ESC key
    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()