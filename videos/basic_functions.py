import cv2 as cv

img=cv.imread(r"C:\Users\DELL\Downloads\cat.jpg")
cv.imshow(r"C:\Users\DELL\Downloads\cat.jpg",img)
cv.waitKey(0)


# converting an image to grayscale
'''
gray=cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow("Gray Image",gray)
cv.waitKey(0)
'''
#blur an image

blur=cv.GaussianBlur(img, (3,3),cv.BORDER_DEFAULT)  #(3,3) is the kernel size, which determines the amount of blurring applied to the image. A larger kernel size will result in a more blurred image.
cv.imshow("Blur Image",blur)
cv.waitKey(0)


#edge cascade

canny=cv.Canny(blur,125,175) #(125,175) are the threshold values for edge detection. The first value is the lower threshold, and the second value is the upper threshold. Edges with intensity gradient above the upper threshold are considered strong edges, while edges with intensity gradient below the lower threshold are considered weak edges. Edges with intensity gradient between the two thresholds are considered weak edges and will be included in the final output if they are connected to strong edges.
cv.imshow("canny edges",canny)
cv.waitKey(0)


#dilating an image
#white portion of the image will be increased in size and the black portion of the image will be decreased in size. This is useful for increasing the size of objects in an image or for filling in small gaps in an object.

dilated=cv.dilate(canny,(7,1),iterations=3) #(7,7) is the kernel size, which determines the amount of dilation applied to the image. A larger kernel size will result in a more dilated image. iterations=3 specifies the number of times the dilation operation is applied to the image. and iterations=3 means that the dilation operation will be applied three times to the image, resulting in a more pronounced effect.
cv.imshow("Dilated Image",dilated)
cv.waitKey(0)

#eroding an image
#black portion of the image will be increased in size and the white portion of the image will be decreased in size. This is useful for decreasing the size of objects in an image or for removing small objects from an image.
eroded=cv.erode(dilated,(3,3),iterations=1) #(3,3) is the kernel size, which determines the amount of erosion applied to the image. A larger kernel size will result in a more eroded image. iterations=1 specifies the number of times the erosion operation is applied to the image. and iterations=1 means that the erosion operation will be applied once to the image, resulting in a less pronounced effect.
cv.imshow("Eroded Image",eroded)
cv.waitKey(0)


#resize an image

resized=cv.resize(img,(500,500),interpolation=cv.Inter_CUBIC)
cv.imshow("Resized Image",resized)
cv.waitKey(0)

#cropping an image
cropped=img[50:200,200:400]  #cropping the image through exact pixels
cv.imshow("Cropped Image",cropped)
cv.waitKey(0)


