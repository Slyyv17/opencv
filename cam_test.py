import cv2

print("Starting...")
cap = cv2.VideoCapture(0)
print("Opened:", cap.isOpened())

while True:
    ret, frame = cap.read()
    if not ret:
        print("No frame from camera")
        break

    cv2.imshow("Camera test", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()