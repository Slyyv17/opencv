import cv2

img = cv2.imread("rose.jpg", cv2.IMREAD_GRAYSCALE)
if img is None:
    raise SystemExit("Could not open rose.jpg")

cv2.imshow("Photo", img)
cv2.waitKey(0)
cv2.destroyAllWindows()