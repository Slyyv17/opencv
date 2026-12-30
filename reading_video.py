import cv2

vid_cap = cv2.VideoCapture('resources/land_rover_branding.mp4')

if not vid_cap.isOpened():
    print("Error opening the video file")
else:
    # Video details
    width = vid_cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    height = vid_cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    fps = vid_cap.get(cv2.CAP_PROP_FPS)
    frame_count = vid_cap.get(cv2.CAP_PROP_FRAME_COUNT)
    print("Width : ", width)
    print("Height : ", height)
    print("Frames per second : ", fps, "FPS")
    print("Frame count : ", frame_count)

    while vid_cap.isOpened():
        # read() returns a tuple: a bool and the frame
        ret, frame = vid_cap.read()

        if not ret:          # video has ended
            break

        cv2.imshow('Frame', frame)

        # wait 33 ms and check whether q was pressed
        key = cv2.waitKey(33) & 0xFF
        if key == ord('q'):
            break

# Release the video capture object
vid_cap.release()
cv2.destroyAllWindows()