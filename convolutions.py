import cv2
import thresholding_example
img_filepath= "Grayscale stop.jpg"
show_thresholded_image_comparison = False

img = cv2.imread(img_filepath)
cv2.imshow("original", img)
blurred = cv2.blur(src= img, ksize=(3,3))
cv2.imshow("blurred", blurred)

if show_thresholded_image_comparison:
    thresholding_example.compare_thersholding_methods(blurred, name="blurred")
    thresholding_example.compare_thersholding_methods(img)

canny_img = cv2.Canny(img, threshold1=150,threshold2=255)
blurred = cv2.blur(src= img, ksize=(3,3))
canny_img = cv2.Canny(blurred, threshold1=150,threshold2=250)
cv2.imshow("canny", canny_img)

cv2.waitKey(0)

