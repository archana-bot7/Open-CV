import cv2 as cv
import matplotlib.pyplot as plt
from sympy import im

img=cv.imread(r"C:\Users\DELL\Downloads\Marketing-Growth-207.jpg")
cv.imshow("image",img)


'''
#converting into grayscale
gray=cv.cvtColor(img,cv.COLOR_RGB2GRAY)

cv.imshow("grayscale",gray)
cv.waitKey(0)


#BGR to HSV

hsv=cv.cvtColor(img,cv.COLOR_BGR2HSV)
cv.imshow("hsv",hsv)
cv.waitKey(0)

#BGR to L*a*b

lab=cv.cvtColor(img,cv.COLOR_BGR2LAB)
cv.imshow("LAB",lab)
cv.waitKey(0)

#BGR to RGB

rgb=cv.cvtColor(img,cv.COLOR_BGR2RGB)
cv.imshow("rgb",rgb)


#showing the image in matplotlib
plt.imshow(rgb)
plt.show()

cv.waitKey(0)

'''

#hsv is not directly connected to grayscale image so first we convert it into bgr image 

hsv=cv.cvtColor(img,cv.COLOR_HSV2BGR)
cv.imshow("hsv to bgr",hsv)
cv.waitKey(0)


#lab to bgr

lab_bgr=cv.cvtColor(img,cv.COLOR_LAB2BGR)
cv.imshow("labto bgr",lab_bgr)

cv.waitKey(0)