# Image processing
This repository is for compiling the information I have gathered about machine vision, that is to be used as a re-learning tool in the future for reminding of core concepts and common issues. 

### Useful Resources
Building machine vision from the ground up can be incredibly difficult. The common myth that is said about machine vision goes something like:  "A professor decided to embark on solving computer vision. He envisioned it would take a summer and two interns to solve. 3 industries and 50 years later, the problem horizon has only gotten larger." 
Therefore it is necessary to stand tall on the shoulders of the giants that came before  us:   

Open-cv : one of the most widely known and used computer vision libraries. [Open-CV - getting started](https://docs.opencv.org/4.x/d9/df8/tutorial_root.html)

Python: easy to write, hard to maintain. [Python - getting started](https://www.python.org/about/gettingstarted/)

## Introduction 
Images in computers are effectively stored as matrixes of numbers, where each cell in the matrix represents the pixel value in that 
For example: if we have a 3 x 3 black and white image pixel we effectively have the following  3x3 matrix:

<table>
  <tr style="border: 1px">
    <td style="border: 1px solid; text-align: center">127</td>
    <td style="border: 1px solid; text-align: center">0</td>
    <td style="border: 1px solid; text-align: center">0</td>
    <td rowspan=3> corresponding to --> </td>
    <td rowspan=3> 
            <div><img src="3x3pixels_bw.png" style="width: 100px; 
            image-rendering: pixelated;" alt="3x3 color image"/> </td>
  </tr>
   <tr>
    <td style="border: 1px solid; text-align: center">0</td>
    <td style="border: 1px solid; text-align: center">255</td>
    <td style="border: 1px solid; text-align: center">0</td>
  </tr>
   <tr>
    <td style="border: 1px solid; text-align: center">0</td>
    <td style="border: 1px solid; text-align: center">0</td>
    <td style="border: 1px solid; text-align: center">127</td>
  </tr>
</table> 

When we have color images, we actually store the blue, green, and red values in each cell:

<table>
  <tr style="border: 1px">
    <td style="border: 1px solid; text-align: center">255, 0, 0</td>
    <td style="border: 1px solid; text-align: center">0, 255, 0</td>
    <td style="border: 1px solid; text-align: center">0, 0, 255</td>
    <td rowspan=3>  --> </td>
    <td rowspan=3> 
            <img src="3x3pixels_color.png" style="width:100; 
            image-rendering: pixelated;" alt="3x3 color image"/> 
    </td> 
  </tr>
   <tr>
    <td style="border: 1px solid; text-align: center">127, 127, 0</td>
    <td style="border: 1px solid; text-align: center">0, 127, 127  </td>
    <td style="border: 1px solid; text-align: center">  127, 0, 127</td>
  </tr>
   <tr>
    <td style="border: 1px solid; text-align: center">0, 0, 0</td>
    <td style="border: 1px solid; text-align: center">127, 127, 127</td>
    <td style="border: 1px solid; text-align: center">255, 255, 255</td>
  </tr>
</table> 


An entertaining explanation of how images work on computers can be seen in the video [Stand-up comedy routine about Spreadsheets](https://www.youtube.com/watch?v=UBX2QQHlQ_I&t=120) by Matt Parker.

The images seen above were created using the code [create_an_image.py](create_an_image.py)

As you can likely tell, from the preious tables and the code, when we use color, the amount of data that we need to manage becomes far more complicated. For that reason, images that are processed through machine vision algorhithms are often converted to grayscale or binary images. Getting grayscale or thresholded images can be significantly impacted by the way you convert your color image into black and white.In order to understand how to filter colors from images, it may be useful to understand [color spaces](#color-spaces), as these can often simplify methods of filtering.

### Thresholding
Thresholding is the simple act of setting a limit above which all values are equal to the maximum, and everything below is equal to the minimum. This turns any image into a binary image. 

It can be done in many ways, and the way it is done can siginificantly impact the output image.
[The open cv docs](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) have a good introduction to the topic, regarding simple and adaptive thresholding. 

![Example of theshold comparison](Th_comparison.png)

In general, adaptive is nice, until you get junk data, then it can cause a massive headache to figure out how the thresholding is impacting your desired output. Simple thresholding is more predictable, and if there is good enough control of the lighting and environment it should be easier to implement and maintain. As long as you know how it can be impacted, you can fix it. Usually the simpler the better. 

 

## Convolution
is simply the process of doing a repeated transformation to each pixel in the image. With the help of convolution, we are able to transform an image in many ways.  An excellent introduction to the topic is the [video on it by 3blue1brown](https://www.youtube.com/watch?v=KuXjwB4LzSA). 

These are used in many different commonly used functions: 

#### Blur
Blur is used to simulate the blur that you would get from having a camera out of focus. In most computer vision applications this helps remove image grain, rough textures, or small imperfections that would otherwise adversely influence the image. This can be easily seen by applying a 3x3 pixel blurring to the image that we used in the thresholding example, we are able to remove much of the spotty grain, and create more clear separation between features.
![blurred images](Comparing_blurred_to_original.png) 

Blur could also be attained when capturing the image by setting the focus slightly off the target, but the blur would not be uniform. By doing it during image ingest, the result is more consistent. 

#### Edge detection (Canny)

There are many methods for finding lines in an image, but Canny is perhaps the most popular due to its robustness. Canny checks whether the intensity gradients in an image exceed certain thresholds (set by user). If they do, a line is detected, otherwise no line is drawn. The [open CV Canny docs](https://docs.opencv.org/4.x/da/d22/tutorial_py_canny.html) explain it particularly well.

![Canny to blurred comparison](Canny_comparison.png)

Effectively this is an easy way to find edges from an image, though it may not be optimally performant because the convolution needs to be done for every single pixel. Additionally, in images with a lot of detail, it may struggle with being able to pick out the most critical features if pre-processing of the image has not been done. 
Improvements can be made to the performance by using other methods (for example by using [deep learning](https://medium.com/@VK_Venkatkumar/edge-detection-gradient-sobel-prewitt-canny-vs-deep-learning-holistically-nested-approach-49bff706ae57)), but realistically canny is often good enough.


### Masking
By masking we mean the process of "covering up" parts of the image that we may not particularly be interested in. This can save substantial time when trying to [template match](#template-matching)


### Color spaces
You may be familiar, that all colors can be made by combining red green and blue, however this is not the only way that colors can be created.
Wikipedia provides a good introduction to [color space](https://en.wikipedia.org/wiki/Color_space).

The general gist is: colors can be made in many ways. Either by adding subtracting or by referencing the "nearness" of different colors. Therefore, when working with colors, you may be able to "slice" the color wheel in different ways by applying the different color spaces. In the table below, I have listed 3 examples of common types of color spaces, and how they generate colors. 

<table>
  <tr style="border: 1px">
    <td style="border: 1px solid; text-align: center"> Colorspace name </td>
    <th style="border: 1px solid; text-align: center"> RGB </td>
    <th style="border: 1px solid; text-align: center"> CNYK </td>
    <th style="border: 1px solid; text-align: center"> HSV </td>
  </tr> 
  <tr style="border: 1px">
    <td style="border: 1px solid; text-align: center"> Description </td>
    <td style="border: 1px solid; text-align: center"> Red, Green, Blue </td>
    <td style="border: 1px solid; text-align: center"> Cyan, magenta, yellow and black.</td>
    <td style="border: 1px solid; text-align: center"> Hue, Saturation and Value</td>
  </tr>
  <tr style="border: 1px">
    <td style="border: 1px solid; text-align: center"> Method of generating color (example) </td>
    <td style="border: 1px solid; text-align: center"> Colors are added together to create a brighter color (LED's) </td>
    <td style="border: 1px solid; text-align: center"> Colors are subtracted from white light ( printer ink)</td>
    <td style="border: 1px solid; text-align: center"> Colors are chosen based on the "direction" and the brightness (like painters mixing paint) </td>
  </tr>
  <tr style="border: 1px">
    <td style="border: 1px solid; text-align: center"> Colorspace image </td>
    <td style="border: 1px solid; text-align: center"> <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/c/c2/AdditiveColor.svg/1280px-AdditiveColor.svg.png" alt="3x3 color image"/>  </td>
    <td style="border: 1px solid; text-align: center"> <img src="https://upload.wikimedia.org/wikipedia/commons/1/19/SubtractiveColor.svg" alt="cmyk color space"/> </td>
    <td style="border: 1px solid; text-align: center"> <img src="https://upload.wikimedia.org/wikipedia/commons/3/33/HSV_color_solid_cylinder_saturation_gray.png" alt="3x3 color image"/> </td>
  </tr>
</table>


Lets take a color image with various colors in it.
Lets say that we wanted to filter out all colors except for yellow.

### Template Matching
Template matching is the common term for the process of finding an image inside an image. This can be extremely helpful when you are, for example, using machine vision to find fiducials in manufacturing machines. 

The way this works is by creating an example of the "template" of the image you want to search for in the larger image. By using this template, we step through the larger image, and compare the pixel values with the template. We then record the closeness to the template. We can set a threshold (usually as a value between 0 and 1.0) for how good the match needs to be before we consider it a match.

This method may not work directly for images where the "target" in your image is rotated compared to your template image. To rectify this, you can rotate the template and try again. 

![Template matching and rotated images](Template_matching_with_rotation.png)

When trying to run this approach in a performant way, the crux is often setting adequate quality thresholds and rotation steps you wish search with, without causing too long search times. Downsizing the image and the template can be extremely good for speeding up the search, but may result in less accurate identification. 

It is often suggested to run a quick preliminary search with a reduced resolution and accuracy that narrows down the search space, followed by a more thorough and higher quality search with only the identified locations cropped. 



### Storage and size
Storing handling and processing images can take up a lot of space. Therefore it may be useful to know about common formats, and how they impact the quality of the data you end up storing.  
The images are not often stored as the arrays, as they would require a lot of space. Instead clever tricks have been defined to reduce the amount of space needed for the images.
Most common formats: 
    PNG: lossless compression
    JPG: lossy compression, level of loss settable, can be very good compression at little expense.  