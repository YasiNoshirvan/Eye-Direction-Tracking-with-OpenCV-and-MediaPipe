import cv2 as cv
import numpy as np
from cvzone.FaceDetectionModule import FaceDetector
from cvzone.FaceMeshModule import FaceMeshDetector

LEFT_EYE = [362, 382, 381, 380, 374, 373, 390, 249, 263, 466, 388, 387, 386, 385, 384, 398]


detector = FaceDetector()
meshdetector = FaceMeshDetector(maxFaces=1)

cap = cv.VideoCapture("eye_tracking.mp4")

#face_img = cv.imread("face_hd.jpg")
#if face_img is None:
 #   raise FileNotFoundError("Image not found: face_hd.jpg")
#face_img2 = face_img.copy()


while(True):
    rec , frame = cap.read()
    rec , frame2 = cap.read()

    face_img, bbox = detector.findFaces(frame)
    face_img, faces = meshdetector.findFaceMesh(frame2)

    if bbox:
       center = bbox[0]["center"]

       if faces:
         #  for i in range(0,len(faces[0])):
          #     cv.putText(face_img , str(i) , (faces[0][i][0], faces[0][i][1]), cv.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0,255), 1 , cv.LINE_AA)
           left_eye_points = np.array([[faces[0][p][0] , faces[0][p][1]] for p in LEFT_EYE])
          # cv.fillPoly(face_img, pts = [left_eye_points], color = 255)
           (ex,ey,ew,eh) = cv.boundingRect(left_eye_points)
          # cv.rectangle(face_img, (ex, ey), (ex+ew, ey+eh), (255, 255, 255))
           eye_roi = frame2[ey:ey+eh, ex:ex+ew]
           eye_roi_gr = cv.cvtColor(eye_roi, cv.COLOR_BGR2GRAY)
           _, iris = cv.threshold( eye_roi_gr, 40, 255, cv.THRESH_BINARY_INV)
           contours , _ = cv.findContours(iris, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)
           contours = sorted (contours, key=lambda x: cv.contourArea(x), reverse=True)
       
           if contours:
               (ix, iy, iw, ih) = cv.boundingRect(contours[0])
               ix_cntr, iy_cntr = ix+int(iw/2)+ex , iy+int(ih/2)+ey
               cv.circle(frame2 , (ix_cntr , iy_cntr) , 5 , (0, 0, 255), -1)
       
               ix_cntr_e , iy_centr_e = ix + int(iw/2) , iy + int(ih/2)


               offset = 5
               if ix_cntr_e > int(ew/2) + offset:
                   text = "Right"
               elif ix_cntr_e < int(ew/2) - offset:
                   text = "Left"
               else:
                   text = "Center"

               cv.putText(frame2, text , (100,100), cv.FONT_HERSHEY_PLAIN, 3, (0,60,0),1 )

    cv.imshow('frame2', frame2)
    if cv.waitKey(25) & 0xFF == ord('q'):
        break


cap.release()
cv.destroyAllWindows()
