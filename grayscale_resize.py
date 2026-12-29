# Resize the image to 100 × 100, 300 × 300 and 600 × 600. 
# What happens to the quality, and which size would you pick for a model, and why?
import os
import cv2 as cv

# All results are saved in one separate folder
os.makedirs("output_images", exist_ok=True)

img=cv.imread("dog_image.jpg")
# Check that the image loaded before using it (imread returns None on failure)
if img is None:
    raise SystemExit("Error: dog_image.jpg not found. Run this from the project folder.")

# cv.resize takes (width, height). 300x300 is my pick: it keeps enough detail
# while being much smaller to process than 600x600
resized_img1=cv.resize(img,(100,100))
resized_img2=cv.resize(img,(300,300))
resized_img3=cv.resize(img,(600,600))

cv.imshow("Resized image of (100,100)",resized_img1)
cv.imshow("Resized image of (300,300)",resized_img2)
cv.imshow("Resized image of (600,600)",resized_img3)
# Resize the image to a size with a different aspect ratio (for example, 500 × 100).
#  What happens to the picture, and why can that be a problem?
# 500 wide x 100 high: very different from the original, so the dog looks squashed
img_new=cv.resize(img,(500,100))
cv.imshow("Resized image to a different aspect ratio",img_new)
# Save results
cv.imwrite("output_images/q4_resize_100.jpg", resized_img1)
cv.imwrite("output_images/q4_resize_300.jpg", resized_img2)
cv.imwrite("output_images/q4_resize_600.jpg", resized_img3)
cv.imwrite("output_images/q5_resize_500x100.jpg", img_new)

cv.waitKey(0)

cv.destroyAllWindows()
