
import cv2 as cv
import numpy as np

img = cv.imread(r"C:\Users\DELL\Downloads\Marketing-Growth-207.jpg")
cv.imshow("image", img)

# Create a blank black image
#size of the mask should be same dimension of the image

blank = np.zeros(img.shape[:2], dtype='uint8')
cv.imshow('Blank Image', blank)

# Create a circular mask
mask = cv.circle(
    blank,
    (img.shape[1]//2 + 45, img.shape[0]//2),
    100,
    255,
    -1
)
cv.imshow('Mask', mask)

# Apply the mask
masked = cv.bitwise_and(img, img, mask=mask)
cv.imshow('Masked Image', masked)

cv.waitKey(0)
cv.destroyAllWindows()



