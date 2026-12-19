import cv2 as cv

img=cv.imread(r"C:\Users\DELL\OneDrive\Pictures\Saved Pictures\Nepalese beauty in anime style.png")

cv.imshow('image',img)



gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow("gray person", gray)
cv.waitKey(0)


face_cascade_path = cv.data.haarcascades + 'haarcascade_frontalface_default.xml'
haar_cascade = cv.CascadeClassifier(face_cascade_path)

faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=3)


print(f'Number of faces found = {len(faces_rect)}')

for (x, y, w, h) in faces_rect:

    cv.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)

cv.imshow('Detected Faces', img)


cv.waitKey(0)
cv.destroyAllWindows()