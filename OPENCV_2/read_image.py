import cv2

img1 = cv2.imread('photo/cat1.jpg')

cv2.imshow('cat1', img1)
cv2.waitKey(0)
cv2.destroyAllWindows()
