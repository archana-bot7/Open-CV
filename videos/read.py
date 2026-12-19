import cv2 as cv

img=cv.imread(r"C:\Users\DELL\OneDrive\Pictures\Saved Pictures\IMG-20250422-WA0061.jpg.jpeg")

cv.imshow(r"C:\Users\DELL\OneDrive\Pictures\Saved Pictures\IMG-20250422-WA0061.jpg.jpeg",img)

cv.waitKey(0)


#resizing an image 
resized = cv.resize(img, (500, 400))  # width=300, height=200
cv.imshow("Resized Image", resized)
cv.waitKey(0)


