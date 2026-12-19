import cv2 as cv
import numpy as np

img=cv.imread(r"C:\Users\DELL\Downloads\cat.jpg")

cv.imshow("image",img)

#Translation is the process of moving an image from one location to another in a 2D space. It involves shifting the position of each pixel in the image by a certain amount in the x and y directions. This can be useful for tasks such as image registration, where multiple images need to be aligned, or for creating animations or visual effects.


def  translate(img,x,y):
    transmatrix=np.float32([[1,0,x],[0,1,y]])  #transmatrix is a 2x3 matrix that defines the translation operation. The first row of the matrix specifies the horizontal translation (x), and the second row specifies the vertical translation (y). The third column is used for homogeneous coordinates and is set to 1.  
    dimensions=(img.shape[1],img.shape[0])
    return cv.warpAffine(img,transmatrix,dimensions)


#-x==left
#-y==up
#x=right
# y=down

translated=translate(img,100,100)
cv.imshow("Translated Image",translated)

cv.waitKey(0)

#Rotation is the process of rotating an image around a specific point, usually the center of the image. It involves changing the position of each pixel in the image based on a specified angle of rotation. This can be useful for tasks such as image alignment, object recognition, or creating visual effects.

def rotate(img,angle,rotpoint=None):
    (height,width)=img.shape[:2]

    if rotpoint is None:
        rotpoint=(width//2,height//2)

    rotmat =cv.getRotationMatrix2D(rotpoint,angle,1.0)  #rotpoint=point to rotate around  #multiplication lets you rotate an image
    dimensions=(width,height)

    return cv.warpAffine(img,rotmat,dimensions)

rotated=rotate(img,-45)
cv.imshow("rotated image",rotated)
cv.waitKey(0)

rotated_rotated=rotate(img,-90)
cv.imshow("rotated rotated image",rotated_rotated)
cv.waitKey(0)

#resizing an image

resized=cv.resize(img,(500,500), interpolation=cv.INTER_CUBIC)
cv.imshow("Resized Image",resized)
cv.waitKey(0)

#flipping an image is the process of creating a mirror image of the original image by reversing the order of pixels along a specified axis. This can be useful for tasks such as data augmentation, where multiple variations of an image are needed for training machine learning models, or for creating visual effects.

flip=cv.flip(img,1) #1 is for horizontal flip, 0 is for vertical flip, -1 is for both horizontal and vertical flip
cv.imshow("flipped image",flip)
cv.waitKey(0)


#cropping an image is the process of selecting a rectangular region of interest (ROI) from an image and discarding the rest of the image. This can be useful for tasks such as focusing on a specific object or area in an image, removing unwanted background or noise, or creating thumbnails or previews of an image.

cropped=img[200:400,300:500]
cv.imshow("cropped image",cropped)
cv.waitKey(0)

