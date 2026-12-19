import cv2 as cv
import numpy as np

img=cv.imread(r"C:\Users\DELL\Downloads\cat.jpg")
cv.imshow('cats',img)

gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow('gray',gray)

cv.waitKey(0)


#for detecting contours firts find the edges of the image  

canny=cv.Canny(gray,125,175)  #125 and 175 are the threshold values
cv.imshow('canny',canny)


#for finding contours there is another way that is using the threshold 
'''
ret,thresh=cv.threshold(gray,125,255,cv.THRESH_BINARY)
cv.imshow('thresh',thresh)

'''
contours,hierarchies=cv.findContours(canny,cv.RETR_LIST,cv.CHAIN_APPROX_NONE)
print(f'{len(contours)} contour(s) found!') #returns the list of the contours








cv.waitKey(0)




