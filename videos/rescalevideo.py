import cv2 as cv

img=cv.imread(r"C:\Users\DELL\OneDrive\Pictures\Saved Pictures\IMG-20250422-WA0061.jpg.jpeg")
cv.imshow(r"C:\Users\DELL\OneDrive\Pictures\Saved Pictures\IMG-20250422-WA0061.jpg.jpeg",img)



#its used for changing the resolution of an existing images/vdeos
def rescaleFrame(frame, scale=0.75):
    #images, videos and live videos
    width=int(frame.shape[1]*scale)
    height=int(frame.shape[0]*scale)

    dimensions=(width,height)

    return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA)

capture=cv.VideoCapture(r"C:\Users\DELL\OneDrive\Pictures\Saved Pictures\Snapchat-107958422.mp4")


#incase if you want to rezie or change the resolution of an live image or video 

def changeRes(width,height):
    #live video
    capture.set(3,width)  #3 is for width
    capture.set(4,height) #4 is for height

#you use while loop inorder to display the videos 
while True:
    isTrue, frame=capture.read()

    frame_resized=rescaleFrame(frame,scale=0.2)
    
    cv.imshow(r"C:\Users\DELL\OneDrive\Pictures\Saved Pictures\Snapchat-107958422.mp4",frame_resized)
    cv.imshow("Video Resized",frame_resized) 
    
    if cv.waitKey(20) & 0xFF==ord('d'):
        break

capture.release()   #after capturing a video you must release that video 
cv.destroyAllWindows()  #after displaying the videos you dont need windows anymore



