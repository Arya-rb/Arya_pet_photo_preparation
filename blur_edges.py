#Q6: Blur the image with kernel sizes (3, 3), (9, 9) and (21, 21) and compare them. 
# What happens as the kernel grows?
import os
import cv2 as cv

# All results are saved in one separate folder
os.makedirs("output_images", exist_ok=True)
img=cv.imread("dog_image.jpg")
# Check that the image loaded before using it (imread returns None on failure)
if img is None:
    raise SystemExit("Error: dog_image.jpg not found. Run this from the project folder.")
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
# Kernel sizes must be odd; sigma 0 lets OpenCV work it out from the size
blur_1=cv.GaussianBlur(img,(3,3),0)
blur_2=cv.GaussianBlur(img,(9,9),0)
blur_3=cv.GaussianBlur(img,(21,21),0)

# Display images
cv.imshow("Original Image", img)
cv.imshow("Blur 3x3", blur_1)
cv.imshow("Blur 9x9", blur_2)
cv.imshow("Blur 21x21", blur_3)

#Q7: Run Canny with thresholds (50, 100), (100, 200) and (200, 300). 
# What changes each time?
# Q7: Canny Edge Detection

# Higher thresholds keep only stronger edges
edge_1 = cv.Canny(gray, 50, 100)
edge_2 = cv.Canny(gray, 100, 200)
edge_3 = cv.Canny(gray, 200, 300)

# Display edge images
cv.imshow("Canny 50-100", edge_1)
cv.imshow("Canny 100-200", edge_2)
cv.imshow("Canny 200-300", edge_3)

# Q8: Canny on Original and Blurred Images

# Canny on original grayscale image
edges_original = cv.Canny(gray, 100, 200)

# (5, 5) removes fine grass and fur noise without losing the dog's outline
gray_blur = cv.GaussianBlur(gray, (5, 5), 0)

# Canny on blurred grayscale image
edges_blurred = cv.Canny(gray_blur, 100, 200)

# Display results
cv.imshow("Original Grayscale", gray)
cv.imshow("Canny on Original", edges_original)
cv.imshow("Blurred Grayscale", gray_blur)
cv.imshow("Canny on Blurred Image", edges_blurred)



# Save results
cv.imwrite("output_images/q6_blur_3.jpg", blur_1)
cv.imwrite("output_images/q6_blur_9.jpg", blur_2)
cv.imwrite("output_images/q6_blur_21.jpg", blur_3)
cv.imwrite("output_images/q7_canny_50_100.jpg", edge_1)
cv.imwrite("output_images/q7_canny_100_200.jpg", edge_2)
cv.imwrite("output_images/q7_canny_200_300.jpg", edge_3)
cv.imwrite("output_images/q8_canny_original.jpg", edges_original)
cv.imwrite("output_images/q8_blurred_gray.jpg", gray_blur)
cv.imwrite("output_images/q8_canny_blurred.jpg", edges_blurred)

cv.waitKey(0)
cv.destroyAllWindows()
