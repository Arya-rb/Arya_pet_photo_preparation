#OpenCV Task – Pet Shelter Photo Preparation

Reading and Inspecting
Q1. Why do colour and grayscale image shapes differ?
A colour image has three channels: Blue, Green and Red (BGR), so its shape contains height, width and channels. A grayscale image has only one brightness value per pixel, so it has only height and width.

Q2. What does the pixel value at img[100, 150] show?
- Colour: Returns three intensity values in Blue, Green and Red (BGR) order.
- Grayscale: Returns a single brightness value between 0 (black) and 255 (white).
OpenCV uses BGR instead of RGB.

Q3. What happens if the filename is wrong in cv.imread()?
If the image path is incorrect, cv.imread() returns None. We check this using an if condition and display an error message if the image is not loaded.
Grayscale and Resizing

Q4. What happens when resizing to 100 × 100, 300 × 300 and 600 × 600?
- 100 × 100: Loses important details.
- 300 × 300: Maintains a reasonable level of detail with less processing.
- 600 × 600: Larger image, but does not add new details and requires more memory.
My choice: 300 × 300, because it offers a good balance between image quality and processing efficiency. The final size should also match the model's requirements.

Q5. What happens when changing the aspect ratio to 500 × 100?
The image becomes stretched horizontally and compressed vertically. This changes the animal's original shape and may affect model predictions. Maintaining the original aspect ratio helps avoid distortion.

Blur and Edges
Q6. What happens as the Gaussian blur kernel grows?
Gaussian blur smooths an image by averaging neighbouring pixels.
- 3 × 3: Slight blur with most details preserved.
- 9 × 9: More noticeable blur and fewer fine details.
- 21 × 21: Strong blur with significant detail loss.
Larger kernels produce stronger blurring. Odd-sized kernels are commonly used to provide a centre pixel.

Q7. What changes when using different Canny thresholds?
Canny Edge Detection identifies boundaries in an image.
- (50, 100): Detects more edges, including noise.
- (100, 200): Provides a balance between important edges and noise.
- (200, 300): Detects mostly strong edges, while weaker edges may disappear.
Higher thresholds generally result in fewer detected edges. Canny uses hysteresis thresholding to retain connected edges.

Q8. Which gives cleaner edges: original or blurred image?
The blurred image generally produces cleaner edges because blurring reduces small variations and noise before edge detection.
This helps Canny focus on important boundaries, such as the animal's outline. However, too much blur can remove useful details.

NumPy Images
Q9. How are 200 × 200 black and white images represented?
A grayscale image is represented as a NumPy array of pixel values.
- Black image: All pixels have value 0.
- White image: All pixels have value 255.
The uint8 data type stores pixel values between 0 and 255.

Q10. What happens when applying Canny to an image created using np.eye?
The np.eye() function creates an identity matrix with diagonal values of 1 and all other values as 0.
Multiplying it by 255 creates a white diagonal line on a black background. Canny detects the intensity changes on both sides of the line, producing two edge boundaries.
