import cv2
import numpy as np

image = cv2.imread("car.jpg")


# Set rows and columns
# lets downsize the image using new  width and height
down_height = 300
down_width = 200

down_points = (down_height, down_width) # dsize
resize_down = cv2.resize(image, down_points, interpolation=cv2.INTER_LINEAR)

# increase the size of the image
# SET ROWS AND COLUMNS
up_width = 800
up_height = 400
up_points = (up_width, up_height)

resize_up = cv2.resize(image, up_points, interpolation=cv2.INTER_LINEAR)

# Display images
cv2.imshow('Resized down by defining the height and width: ', resize_down)

cv2.waitKey()

cv2.imshow("Resized up by defining the height and width: ", resize_up)

cv2.waitKey()
cv2.destroyAllWindows()