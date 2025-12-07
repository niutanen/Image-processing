import cv2
import numpy as np


search_imagepath ="Grayscale stop.jpg"

search_image = cv2.imread(search_imagepath)
search_image_rotated = cv2.rotate(search_image, cv2.ROTATE_90_CLOCKWISE)

my_template = search_image[10:50,35:85].copy()

def find_in_image(template,image):
    match_img = cv2.matchTemplate(image,template,cv2.TM_CCOEFF_NORMED)

    cv2.imshow("my_template", template)
    cv2.imshow("match_img",match_img)

    threshold = 0.8
    loc = np.where( match_img >= threshold)
    template_width, template_height,__ = my_template.shape
    print(loc) 
    for pt in zip(*loc[::-1]):
        cv2.rectangle(image, pt, (pt[0] + template_width, pt[1] + template_height), (0,0,255), 1)
        print(f"found result above threshold {pt}")
    if len(loc[0])<1: print("no matches found")
    cv2.imshow("original_image", image)
    cv2.waitKey(0)


find_in_image(template=my_template,image=search_image)
find_in_image(template=my_template,image=search_image_rotated) # no matches

## Rotate the template
rot_mat = cv2.getRotationMatrix2D( (my_template.shape[1]//2, my_template.shape[0]//2), -90, 1 )
rotated_template = cv2.warpAffine(my_template, rot_mat,
    (my_template.shape[0], my_template.shape[1]))
find_in_image(rotated_template,search_image_rotated)