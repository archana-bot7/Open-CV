import cv2 as cv
capture=cv.VideoCapture(r"C:\Users\DELL\OneDrive\Pictures\Saved Pictures\Snapchat-107958422.mp4")


#you use while loop inorder to display the videos 
while True:
    isTrue, frame=capture.read()
    cv.imshow(r"C:\Users\DELL\OneDrive\Pictures\Saved Pictures\Snapchat-107958422.mp4",frame)
    if cv.waitKey(20) & 0xFF==ord('d'):
        break

capture.release()   #after capturing a video you must release that video 
cv.destroyAllWindows()  #after displaying the videos you dont need windows anymore


cv.waitKey(0)