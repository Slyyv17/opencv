import cv2
import numpy as np

img = cv2.imread('test.png')
print(img.shape)

cv2.imshow("Original", img)

# cropping an image
cropped_img = img[80:200, 150:330]

# display cropped image
cv2.imshow("Cropped image", cropped_img)

# save the cropped image
cv2.imwrite("Cropped image.png", cropped_img)

cv2.waitKey(0)
cv2.destroyAllWindows()