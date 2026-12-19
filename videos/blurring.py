import cv2 as cv

# Read the image
img = cv.imread(r"C:\Users\DELL\Downloads\Marketing-Growth-207.jpg")

# Good practice: check if the image loaded successfully
if img is None:
    print("Error: Could not load image. Check the file path.")
    exit()

cv.imshow("Original", img)

# Averaging
average = cv.blur(img, (7, 7))
cv.imshow('Average Blur', average)

# Gaussian blur
gauss = cv.GaussianBlur(img, (7, 7), 0)
cv.imshow('Gaussian Blur', gauss)

# Median blur
median = cv.medianBlur(img, 3)
cv.imshow("Median Blur", median)

# Bilateral blur (most effective — preserves edges)
bilateral = cv.bilateralFilter(img, 5, 15, 15)
cv.imshow("Bilateral", bilateral)

# ONE waitKey at the very end — waits for a key press, then exits
cv.waitKey(0)

cv.destroyAllWindows()

