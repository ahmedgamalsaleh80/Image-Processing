Image Processing:

This project is a simple Image Processing application built for introductory Digital Image Processing (DIP) courses.
The application allows users to load an image, apply different image processing filters step by step, and visualize the histogram after each operation.

The main idea of the project is the image processing pipeline:

Original Image -> Median Filter -> Sobel Filter -> Binary Threshold

Each filter is applied to the latest processed image instead of the original image, which simulates how real image processing systems work.

Features
Upload and process images interactively.
Apply multiple image processing filters.
Real-time image preview.
Histogram visualization using Matplotlib.
Reset image to the original uploaded version.
Download the processed image.
Beginner-friendly and well-organized Python code.
Streamlit-based responsive web interface.
Technologies Used
Python
OpenCV
Streamlit
Matplotlib
Pillow
NumPy
Filter Groups
Low Pass Filters
Mean Filter

Smooths the image by replacing each pixel with the average of neighboring pixels.
Useful for reducing random noise but may blur image details.

Median Filter

Replaces each pixel with the median value from nearby pixels.
Very effective for removing Salt-and-Pepper Noise.

Gaussian Filter

Applies smoothing using a Gaussian distribution.
Produces more natural blur compared to the Mean Filter.

High Pass Filters
Laplacian Filter

Highlights regions where pixel intensity changes rapidly.
Commonly used for edge enhancement.

Sobel Filter

Detects horizontal and vertical edges separately, then combines the results into one edge image.

Contrast Enhancement
Histogram Equalization

Improves image contrast by redistributing pixel intensity values across a wider range.

For colored images, the equalization is applied only to the brightness channel to preserve natural colors.

Thresholding
Binary Threshold

Converts a grayscale image into a black-and-white image using one fixed threshold value.

Adaptive Threshold

Uses different threshold values for different image regions.
Useful when image lighting conditions are uneven.

Morphology Operations
Erosion

Shrinks bright regions in the image.
Useful for removing small white noise.

Dilation

Expands bright regions in the image.
Useful for filling small gaps and strengthening object boundaries.

Edge Detection
Canny Edge Detection

Detects strong object boundaries using:

Noise reduction
Gradient calculation
Double thresholding
Edge tracking
Histogram Visualization

The application displays a histogram for every processed image.

Grayscale images display a single histogram.
Colored images display separate histograms for:
Blue Channel
Green Channel
Red Channel

Histograms help analyze:

Brightness
Contrast
Intensity distribution
Screenshots

Add screenshots after running the application:

screenshots/main-window.png
screenshots/filter-example.png

Suggested screenshots:

Main application interface
Histogram after applying filters
Example processing pipeline
How to Run
1. Install Python 3

Make sure Python 3 is installed on your computer.

2. Open Terminal

Open a terminal inside the project folder.

3. Install Required Libraries
pip install -r requirements.txt

Or install manually:

pip install streamlit opencv-python pillow matplotlib numpy
4. Run the Application
streamlit run app.py
5. Open in Browser

The application will open automatically at:

http://localhost:8501
Project Structure
.
├── app.py
├── README.md
└── requirements.txt
Important Project Concepts

The application stores two main images:

original_image
The original uploaded image.
processed_image
The latest image after applying filters.

Every new operation updates processed_image, which creates a complete image processing pipeline.

Educational Purpose

This project demonstrates important Digital Image Processing concepts such as:

Image Filtering
Noise Reduction
Edge Detection
Thresholding
Morphology Operations
Histogram Analysis

It is designed for students learning:

Digital Image Processing
Computer Vision basics
OpenCV fundamentals
Interactive Python applications