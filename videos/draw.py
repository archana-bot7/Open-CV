import cv2 as cv
import numpy as np


#creating dummy image
blank=np.zeros((500,500,3),dtype='uint8')  #black image   #3 is color channels (RGB)
cv.imshow("Blank",blank)



#paint the image a certain color (BGR)


#painting certain pixels
blank[200:300,300:400]=0,255,0  #green color


#painting the whole image
blank[:]=255,0,0  #blue color

'''
cv.imshow("blue",blank)
cv.waitKey(0)
'''

# Drawing a rectangle
cv.rectangle(blank,(0,0),(250,250),(0,255,0),thickness=cv.FILLED)  #thickness=cv.FILLED will fill the rectangle with color
cv.imshow("Rectangle",blank)


cv.waitKey(0)


#Draw a circle
cv.circle(blank,(250,250),40,(0,0,255),thickness=5)  #(250,250) center of the circle, 40 is the radius, and (0,0,255) is the color red in BGR format
cv.imshow("Circle",blank)
cv.waitKey(0)


#draw a line
cv.line(blank,(5,0),(500,300),(255,255,255),thickness=3)  #(0,0) is the starting point and (500,500) is the ending point of the line
cv.imshow("Line",blank)
cv.waitKey(0)


#writing text on an image
cv.putText(blank,"Hello World",(255,255),cv.FONT_HERSHEY_TRIPLEX,1.0,(255,255,255),2) #(255,255) is the starting point of the text, cv.FONT_HERSHEY_TRIPLEX is the font type, 1.0 is the font scale, (255,255,255) is the color white in BGR format, and 2 is the thickness of the text
cv.imshow("Text",blank)
cv.waitKey(0)
