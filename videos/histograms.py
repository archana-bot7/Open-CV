import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np
img=cv.imread(r"C:\Users\DELL\OneDrive\Pictures\Saved Pictures\Nepalese beauty in anime style.png")

cv.imshow("image",img)

gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)

cv.imshow("grayscale",img)

#creating a blank image
blank=np.zeros(img.shape[:2],dtype='uint8')

#masking a histogram with a circle
circle=cv.circle(blank,(img.shape[1]//2,img.shape[0]//2), 100,255,-1)

mask=cv.bitwise_and(gray,gray,mask=circle)

#grayscale histogram

gray_hist=cv.calcHist([gray],[0], None,[256],[0,256])


#for masking gray hist
mask=cv.bitwise_and(gray,mask=circle)

#plotting the histogram
plt.figure()
plt.title("grayscale histogram")
plt.xlabel("bins")
plt.ylabel(" # of pixels")

plt.plot(gray_hist)
plt.xlim([0,255])
plt.show()

cv.waitKey(0)



#color histogram
plt.figure()
plt.title("colored histogram")
plt.xlabel("bins")
plt.ylabel(" # of pixels")



#use loop so that it computes one color per channel at a time 
colors=('b','g','r')
for i,col in enumerate(colors):
    hist=cv.calchist([img],[i],mask,[256],[0,256])
    plt.plot(hist,color=col)
    plt.xlim([0,256])

plt.show()

cv.waitKey(0)


