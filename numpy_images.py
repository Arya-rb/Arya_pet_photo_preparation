import os
import cv2 as cv
import numpy as np

# All results are saved in one separate folder
os.makedirs("output_images", exist_ok=True)

# uint8 is the standard 8-bit image type (0 = black, 255 = white)
#Q9: Create a 200 × 200 black image and a white one.
black_image=np.zeros((200,200),dtype=np.uint8)
white_image=255*np.ones((200,200),dtype=np.uint8)

# Display images
cv.imshow("Black Image", black_image)
cv.imshow("White Image", white_image)


#Q10: Create a diagonal-line image with np.eye and run Canny on it.


diagonal_image = np.eye(200, dtype=np.uint8) * 255
#print(diagonal_image)

# 50 and 150 (1:3 ratio) easily detect this high-contrast line
edges = cv.Canny(diagonal_image, 50, 150)

# Display images
cv.imshow("Diagonal Image", diagonal_image)
cv.imshow("Canny Edges", edges)

# Save results
cv.imwrite("output_images/q9_black.jpg", black_image)
cv.imwrite("output_images/q9_white.jpg", white_image)
cv.imwrite("output_images/q10_diagonal.jpg", diagonal_image)
cv.imwrite("output_images/q10_canny.jpg", edges)

cv.waitKey(0)
cv.destroyAllWindows()
