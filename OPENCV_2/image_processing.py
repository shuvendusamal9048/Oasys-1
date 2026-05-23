import cv2

img = cv2.imread('photo/cat1.jpg')

# resizing

img_resized = cv2.resize(img,(640,480))

#Grey
grey =cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

#Blurring 

bluring = cv2.GaussianBlur(img, (7,7), 0)

#egde 
edges = cv2.Canny(img, 100, 200)

cv2.imshow('resized', img_resized)
cv2.imshow('grey', grey)
cv2.imshow('bluring', bluring)
cv2.imshow('edges', edges)
cv2.waitKey(0)
cv2.destroyAllWindows()

