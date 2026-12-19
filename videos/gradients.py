import cv2 as cv
import numpy as np

img = cv.imread(r"C:\Users\DELL\Downloads\Marketing-Growth-207.jpg")

cv.imshow("image", img)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)     

# Laplacian
lap=cv.Laplacian(gray,cv.CV_64F)
lap = np.uint8(np.absolute(lap))             

cv.imshow("Laplacian", lap)

cv.waitKey(0)                                 
cv.destroyAllWindows()                         


#sobel gradient

sobelx=cv.convertScaleAbs(cv.Sobel(gray,cv.CV_64F,1,0))
sobely=cv.convertScaleAbs(cv.Sobel(gray, cv.CV_64F,0,1))
combined_sobel=cv.bitwise_or(sobelx,sobely)

cv.imshow('sobel x',sobelx)
cv.imshow('sobel y',sobely)
cv.imshow('combined Sobel',combined_sobel)


#another method for gradient and both sobel and canny are usually used inorder to detect bigger objects
canny=cv.Canny(gray,150,175)

cv.imshow('canny',canny)

cv.waitKey(0)

