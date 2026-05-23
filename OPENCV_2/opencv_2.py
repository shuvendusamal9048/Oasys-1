import cv2 as cv

img = cv.imread('photo/cat1.jpg',1)

img = cv.line(img,(0,0),(150,150),(255,0,0),15)
img = cv.arrowedLine(img,(0,255),(150,150),(0,0,255),15)


img = cv.rectangle(img,(15,25),(200,150),(0,255,0),5)
img = cv.circle(img,(100,63),55,(0,255,255),-1)
cv.imshow('cat',img)


cv.waitKey(0)
cv.destroyAllWindows()