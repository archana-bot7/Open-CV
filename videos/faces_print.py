
import os
import cv2 as cv
import numpy as np


DIR = (r"C:\Users\DELL\OneDrive\Pictures\Saved Pictures")



features = []
labels = []

# Load the pre-trained Haar Cascade XML classifier for face detection
haar_cascade = cv.CascadeClassifier('haar_face.xml')


def create_train():
    for person in DIR:
        path = os.path.join(DIR, person)
        label = people.index(person)

        for img in os.listdir(path):
            img_path = os.path.join(path, img)

            img_array = cv.imread(img_path)
            gray = cv.cvtColor(img_array, cv.COLOR_BGR2GRAY)

            # Detect faces within the grayscale image
            faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=4)

            # Crop the Region of Interest (ROI) for each detected face
            for (x, y, w, h) in faces_rect:
                faces_roi = gray[y:y+h, x:x+w]
                features.append(faces_roi)
                labels.append(label)

# Run training data extraction 
create_train()
print('Training done ---------------')

# Convert feature and label lists into NumPy arrays
features = np.array(features, dtype='object')
labels = np.array(labels)

# Instantiate OpenCV's built-in LBPH Face Recognizer
face_recognizer = cv.face.LBPHFaceRecognizer_create()


face_recognizer.train(features, labels)


face_recognizer.save('face_trained.yml')
np.save('features.npy', features)
np.save('labels.npy', labels)
