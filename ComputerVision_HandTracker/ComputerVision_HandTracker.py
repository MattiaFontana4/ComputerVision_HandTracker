import os
import time as tm
import cv2 as cv
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

model_path = 'C:/AI_Models/hand_landmarker.task'

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

# Create a hand landmarker instance with the video mode:
options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=model_path),
    num_hands=2,
    running_mode=VisionRunningMode.VIDEO)

# Setup openCV window
window_name = "Hand Tracker"
# Create a named window
cv.namedWindow(window_name, cv.WINDOW_KEEPRATIO)
# Resize the window

cables = [(0,17), (17,13), (13,9), (9,5), (0,1), (5,1), (1,2), (2,3), (3,4), (5,6), (6,7), (7,8), 
          (9,10), (10,11), (11,12), (13,14), (14,15), (15,16), (17,18), (18,19), (19,20)]


with HandLandmarker.create_from_options(options) as landmarker:

   cap = cv.VideoCapture(0)

   if not cap.isOpened():
      print("Cannot open camera")
      exit()
   while True:
      ret, frame = cap.read()

      mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)
      
      frame_timestamp_ms = int(tm.time() * 1000)

      hand_landmarker_result = landmarker.detect_for_video(mp_image, frame_timestamp_ms)



      if hand_landmarker_result.hand_landmarks:
         for hand_landmarks in hand_landmarker_result.hand_landmarks:
            frame_height, frame_width, _ = frame.shape
            for landmark in hand_landmarks:
               x = int(landmark.x * frame_width)
               y = int(landmark.y * frame_height)
               cv.circle(frame, (x, y), 3, (0, 255, 0), -1)

         land_marks = hand_landmarker_result.hand_landmarks

         n_hands = len(land_marks)

         for n_hand in range(n_hands):
            for connection in cables:
               start_idx = connection[0]
               end_idx = connection[1]
         
               cv.line(frame, 
                 (int(hand_landmarker_result.hand_landmarks[n_hand][start_idx].x * frame_width), 
                  int(hand_landmarker_result.hand_landmarks[n_hand][start_idx].y * frame_height)),
                 (int(hand_landmarker_result.hand_landmarks[n_hand][end_idx].x * frame_width), 
                  int(hand_landmarker_result.hand_landmarks[n_hand][end_idx].y * frame_height)),
                 (255, 0, 0), 2)

      if not ret:
         print("Can't receive frame (stream end?). Exiting ...")
         break
      
      cv.imshow(window_name, frame)
      if cv.waitKey(1) == ord('q'):
         break

