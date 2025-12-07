import cv2
import numpy as np
black_and_white_image_matrix = np.array(
    [
        [127,0,0],
        [0,255,0],
        [0,0,127]
    ]
,
)
cv2.imwrite("3x3pixels_bw.bmp", black_and_white_image_matrix) 

color_image_matrix =   np.array([       #b,g,r
        [   [255,0,0],  [0,255,0],      [0,0,255]], #row 1
        [   [127,127,0],[0,127,127],    [127,0,127]], #row 2
        [   [0,0,0],    [127,127,127],  [255,255,255]], #row 3
    ])
print(color_image_matrix)
color_image = cv2.imwrite("3x3pixels_color.png", color_image_matrix) # converts it into the write form
