import cv2
import numpy as np

image = cv2.imread('car.jpg')

# scaling up
scale_up_x = 1.2
scale_up_y = 1.2

# scale down
scale_down = 0.6

scale_f_down = cv2.resize(image, None, fx= scale_down, fy= scale_down, interpolation= cv2.INTER_LINEAR)
scale_f_up = cv2.resize(image, None, fx= scale_up_x, fy= scale_up_y, interpolation= cv2.INTER_LINEAR)

# Display images and press any key to check next image
cv2.imshow('Resized Down by defining scaling factor', scale_f_down)
cv2.waitKey()
cv2.imshow('Resized Up image by defining scaling factor', scale_f_up)
cv2.waitKey()