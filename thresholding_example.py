import cv2
import numpy as np

def compare_thersholding_methods(img:cv2.Mat, name:str=""):
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY )
    cv2.imshow("gray",img_gray)
    cv2.waitKey(1)
    th_value, th_binary = cv2.threshold(src = img_gray, thresh=127,maxval=255, type=cv2.THRESH_BINARY)
    cv2.imshow(f"{name} binary = {th_value}",th_binary)
    
    th_value, th_otsu = cv2.threshold(src = img_gray, thresh=127,maxval=255, type=cv2.THRESH_OTSU)
    cv2.imshow(f"{name} otsu = {th_value}",th_otsu)
   
    th_value, th_tri = cv2.threshold(src = img_gray, thresh=127,maxval=255, type=cv2.THRESH_TRIANGLE)
    cv2.imshow(f"{name} triangle = {th_value}",th_tri)
    
    th_value, th_zero = cv2.threshold(src = img_gray, thresh=127,maxval=255, type=cv2.THRESH_TOZERO)
    cv2.imshow(f"{name} tozero = {th_value}",th_zero)
   
    th_adapt_mean = cv2.adaptiveThreshold(img_gray,255,cv2.ADAPTIVE_THRESH_MEAN_C,\
                cv2.THRESH_BINARY,11,2)
    cv2.imshow(f"{name} adapt mean",th_adapt_mean)
     
    th_adapt = cv2.adaptiveThreshold(img_gray,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C,\
                cv2.THRESH_BINARY_INV,11,2)
    cv2.imshow(f"{name} adaptive gaus",th_adapt)
    cv2.waitKey(0) 

if __name__=="__main__":
    img = cv2.imread("Grayscale stop.jpg")
    compare_thersholding_methods(img)