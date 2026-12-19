
import cv2 as cv
import numpy as np

img = cv.imread(r"C:\Users\DELL\Downloads\Marketing-Growth-207.jpg")

cv.imshow("Original Image", img)

# 1. Splitting the color channels
b, g, r = cv.split(img)

cv.imshow("Blue Channel", b)
cv.imshow("Green Channel", g)
cv.imshow("Red Channel", r)

print("Original image shape:", img.shape)
print("Blue channel shape:", b.shape)
print("Green channel shape:", g.shape)
print("Red channel shape:", r.shape)

# 2. Merging the original color channels
merged = cv.merge([b, g, r])

cv.imshow("Merged Image", merged)

# 3. Creating a blank image
blank = np.zeros(img.shape[:2], dtype="uint8")

# 4. Merging individual channels with blank channels
blue = cv.merge([b, blank, blank])
green = cv.merge([blank, g, blank])
red = cv.merge([blank, blank, r])

cv.imshow("Blue Image", blue)
cv.imshow("Green Image", green)
cv.imshow("Red Image", red)

# 5. Printing shapes
print("Merged image shape:", merged.shape)
print("Blue image shape:", blue.shape)
print("Green image shape:", green.shape)
print("Red image shape:", red.shape)

cv.waitKey(0)
cv.destroyAllWindows()


