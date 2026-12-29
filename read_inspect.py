import cv2 as cv
import os

# All results are saved in one separate folder
os.makedirs("output_images", exist_ok=True)
#Reading and Inspecting
# Load the colour image and a grayscale copy. 
# Print the shape of both and explain why the shapes differ (3 channels against 1).
#Load the image
img=cv.imread("dog_image.jpg")
# Check that the image loaded before using it (imread returns None on failure)
if img is None:
    raise SystemExit("Error: dog_image.jpg not found. Run this from the project folder.")
#Load the grayscale image
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
#display the color image
cv.imshow("dogimage",img)
#display the grayscale image
cv.imshow("Gray scale image",gray)
# Colour: (height, width, 3) because it stores Blue, Green, Red
print("Color image shape",img.shape)
# Grayscale: (height, width) because it stores one intensity per pixel
print("Gray image shape",gray.shape)

#second question
 #Print the pixel value at one position, img[100, 150], in the colour and grayscale images. 
 # What does the colour one show, and in which order (BGR)?

img_pixel=img[100,150]
gray_pixel=gray[100,150]
print("Colour pixel (BGR):", img_pixel)
print("Grayscale pixel:", gray_pixel)

# What does cv.imread return if the file name is wrong? How does the program check for it?
wrong = cv.imread('wrong_image.jpg')  # returns None, no exception

if wrong is None:
    print("Error: Image not found or unable to load.")
else:
    print("Image loaded successfully.")






# Save results
cv.imwrite("output_images/q1_color.jpg", img)
cv.imwrite("output_images/q1_gray.jpg", gray)

cv.waitKey(0)
cv.destroyAllWindows()
