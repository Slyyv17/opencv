import cv2

vid_cap = cv2.VideoCapture(0)

if not vid_cap.isOpened():
    raise SystemExit("Error in opening video")          # fix 5

frame_width = int(vid_cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(vid_cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
frame_size = (frame_width, frame_height)
fps = int(vid_cap.get(cv2.CAP_PROP_FPS)) or 30          # in case it reports 0

output = cv2.VideoWriter('resources/webcam_recording.mp4',   # fix 3
                         cv2.VideoWriter_fourcc(*'mp4v'), fps, frame_size)

print("Recording... press q in the video window to stop")

subtractor = cv2.createBackgroundSubtractorMOG2(detectShadows=False) 

while True:
    ret, frame = vid_cap.read()
    if not ret:
        print("Stream disconnected")
        break

    output.write(frame)
    cv2.imshow('Recording', frame)   
    
    mask = subtractor.apply(frame)
    cv2.imshow('Movement', mask)                  

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

vid_cap.release()
output.release()
cv2.destroyAllWindows()                                 # fix 4