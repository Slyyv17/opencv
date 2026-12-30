import cv2
import numpy as np
import os

img = cv2.imread('test.png')
img_copy = img.copy()
img_height = img.shape[0]
img_width = img.shape[1]

M = 76      # tile height
N = 104     # tile width

os.makedirs("saved patches", exist_ok=True)

for y in range(0, img_height, M):
    for x in range(0, img_width, N):
        height = min(M, img_height - y)
        width = min(N, img_width - x)

        # Slice to the clipped image boundary and make an independent tile.
        tiles = img_copy[y:y + height, x:x + width].copy()
        if tiles.size == 0:
            continue

        output = f"saved patches/tile{x}_{y}.jpg"
        if not cv2.imwrite(output, tiles):
            raise OSError(f"Could not write {output}")
        cv2.rectangle(
            img, 
            (x, y),
            (x + width - 1, y + height - 1),
            (0, 255, 0),
            1,
        )


#Save full image into file directory
cv2.imshow("Patched Image",img)
cv2.imwrite("patched.jpg",img)
  
cv2.waitKey()
cv2.destroyAllWindows()