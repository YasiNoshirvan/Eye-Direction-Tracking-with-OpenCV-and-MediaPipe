import cv2 as cv
import numpy as np
from pathlib import Path
from cvzone.FaceDetectionModule import FaceDetector
from cvzone.FaceMeshModule import FaceMeshDetector

LEFT_EYE = [362, 382, 381, 380, 374, 373, 390, 249, 263, 466, 388, 387, 386, 385, 384, 398]


# cap = cv.VideoCapture(0)

detector = FaceDetector()
meshdetector = FaceMeshDetector(maxFaces=1)

image_path = Path(__file__).resolve().parent / "face_hd.jpg"
face_img = cv.imread(str(image_path))


if face_img is None:
    raise FileNotFoundError("Image not found: face_hd.jpg")
face_img2 = face_img.copy()



face_img, bbox = detector.findFaces(face_img)
face_img, faces = meshdetector.findFaceMesh(face_img)


if bbox:
    center = bbox[0]["center"]
    if faces:
      #  for i in range(0,len(faces[0])):
       #     cv.putText(face_img , str(i) , (faces[0][i][0], faces[0][i][1]), cv.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0,255), 1 , cv.LINE_AA)
        left_eye_points = np.array([[faces[0][p][0] , faces[0][p][1]] for p in LEFT_EYE])
       # cv.fillPoly(face_img, pts = [left_eye_points], color = 255)
        (ex,ey,ew,eh) = cv.boundingRect(left_eye_points)
       # cv.rectangle(face_img, (ex, ey), (ex+ew, ey+eh), (255, 255, 255))
        eye_roi = face_img2[ey:ey+eh, ex:ex+ew]
        eye_roi_gr = cv.cvtColor(eye_roi, cv.COLOR_BGR2GRAY)
        _, iris = cv.threshold(eye_roi_gr, 40, 255, cv.THRESH_BINARY_INV)
        contours , _ = cv.findContours(iris, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)
        contours = sorted (contours, key=lambda x: cv.contourArea(x), reverse=True)

        if contours:
            (ix, iy, iw, ih) = cv.boundingRect(contours[0])
            ix_cntr, iy_cntr = ix+int(iw/2)+ex , iy+int(ih/2)+ey
            cv.circle(face_img2 , (ix_cntr , iy_cntr) , 5 , (0, 0, 255), -1)


            
# Resize image for display
height, width = face_img.shape[:2]

new_width = 700
new_height = int(height * new_width / width)

face_img_resized = cv.resize(face_img2, (new_width, new_height), interpolation=cv.INTER_AREA)

cv.imshow('face_img', face_img_resized)
cv.waitKey(0)
cv.destroyAllWindows()
