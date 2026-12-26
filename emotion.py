from facial_emotion_recognition import EmotionRecognition
import cv2
import os


# Allow the older model format, only while the models load
os.environ["TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD"] = "1"
er = EmotionRecognition(device='cpu') # to load the import package(EmotionRecognition)
del os.environ["TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD"]

cam=cv2.VideoCapture(0)

while True:
    sucess,frame = cam.read()
    frame=er.recognise_emotion(frame,return_type='BGR') # to recognis the emotion in face
    cv2.imshow("Frame",frame) # to show the frame in the camera
    key=cv2.waitKey(1)
    if key==27:
        break
cam.release()
cv2.destroyAllWindows()
    
