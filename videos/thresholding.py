import cv2 as cv

img = cv.imread(r"C:\Users\DELL\Downloads\Marketing-Growth-207.jpg")
if img is None:
    raise FileNotFoundError("Image not loaded — check the file path")

cv.imshow("image", img)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow("gray image", gray)

# simple threshold
thresh_val, thresh = cv.threshold(gray, 150, 255, cv.THRESH_BINARY)
cv.imshow("simple threshold", thresh)

# adaptive threshold
adaptive_thresh = cv.adaptiveThreshold(
    gray, 255,
    cv.ADAPTIVE_THRESH_MEAN_C,   # fixed name
    cv.THRESH_BINARY,
    3,                            # blockSize (must be odd)
    3                             # C
)
cv.imshow("adaptive image", adaptive_thresh)

cv.waitKey(0)
cv.destroyAllWindows()




