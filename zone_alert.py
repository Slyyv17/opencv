import time
import cv2

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise SystemExit("Could not open the camera")

subtractor = cv2.createBackgroundSubtractorMOG2(detectShadows=False)

x1, y1, x2, y2 = 50, 50, 300, 300   # restricted zone
start = time.monotonic()
last_alert = 0

while True:
    ret, frame = cap.read()
    if not ret:
        print("Camera disconnected")
        break

    mask = subtractor.apply(frame)
    mask = cv2.medianBlur(mask, 5)          # remove small specks

    zone = mask[y1:y2, x1:x2]               # rows (y) first, then columns (x)
    moving = cv2.countNonZero(zone) / zone.size

    now = time.monotonic()
    ready = now - start > 3                 # let it learn the background
    intrusion = ready and moving > 0.05     # more than 5% of the zone

    colour = (0, 0, 255) if intrusion else (0, 255, 0)
    cv2.rectangle(frame, (x1, y1), (x2, y2), colour, 2)

    if intrusion and now - last_alert > 5:  # at most one alert every 5 s
        print("ALERT: movement in restricted zone", time.strftime("%H:%M:%S"))
        cv2.imwrite(f"alert_{int(time.time())}.jpg", frame)
        last_alert = now

    cv2.imshow("Sentinel", frame)
    cv2.imshow("Movement", mask)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()