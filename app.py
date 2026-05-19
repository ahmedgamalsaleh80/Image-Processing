import streamlit as st
import cv2
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
import io

# هنا بظبط شكل الصفحه
st.set_page_config(
    page_title="Image Processing App",
    layout="wide"
)

# عنوان الابلكيشن
st.title("Image Processing Desktop Application")

# وصف بسيط
st.write("ارفع صوره وجرب عليها فلاتر ال Image Processing")

# هنا بخزن الصوره الاصليه
if "original_image" not in st.session_state:
    st.session_state.original_image = None

# وهنا الصوره بعد المعالجه
if "processed_image" not in st.session_state:
    st.session_state.processed_image = None

# فانكشن بتحول الصوره ل Gray Scale
def convert_to_gray(image):

    if len(image.shape) == 2:
        return image

    return cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

# فانكشن بتحول BGR ل RGB
def convert_to_rgb(image):

    if len(image.shape) == 2:

        return cv2.cvtColor(
            image,
            cv2.COLOR_GRAY2RGB
        )

    return cv2.cvtColor(
        image,
        cv2.COLOR_BGR2RGB
    )

# فانكشن رسم الهيستوجرام
def show_histogram(image):

    fig, ax = plt.subplots(figsize=(8, 3))

    # لو الصوره جراي
    if len(image.shape) == 2:

        ax.hist(
            image.ravel(),
            bins=256,
            range=(0, 256)
        )

        ax.set_title("Grayscale Histogram")

    # لو الصوره ملونه
    else:

        colors = ("b", "g", "r")
        labels = ("Blue", "Green", "Red")

        for i, color in enumerate(colors):

            ax.hist(

                image[:, :, i].ravel(),

                bins=256,

                range=(0, 256),

                color=color,

                alpha=0.45,

                label=labels[i]
            )

        ax.legend(loc="upper right")

        ax.set_title("Color Histogram")

    ax.set_xlabel("Pixel Intensity")

    ax.set_ylabel("Frequency")

    ax.grid(alpha=0.2)

    return fig

# رفع الصوره
uploaded_file = st.sidebar.file_uploader(

    "Upload Image",

    type=["jpg", "jpeg", "png", "bmp"]
)

# لما المستخدم يرفع صوره
if uploaded_file is not None:

    # بقرا الصوره
    image = Image.open(uploaded_file)

    # بحولها Array
    image = np.array(image)

    # تحويل RGB ل BGR
    image = cv2.cvtColor(
        image,
        cv2.COLOR_RGB2BGR
    )

    # تخزين الصوره الاصليه
    st.session_state.original_image = image

    # اول مره فقط
    if st.session_state.processed_image is None:

        st.session_state.processed_image = image.copy()

# لو فيه صوره
if st.session_state.original_image is not None:

    # السايد بار
    st.sidebar.title("Filters")

    # زرار Reset
    if st.sidebar.button("Reset To Original"):

        st.session_state.processed_image = (
            st.session_state.original_image.copy()
        )

    # تقسيم الفلاتر

    filter_group = st.sidebar.selectbox(

        "Choose Filter Group",

        [
            "Low Pass Filters",
            "High Pass Filters",
            "Contrast Enhancement",
            "Thresholding",
            "Morphology",
            "Edge Detection"
        ]
    )

    # Low Pass Filters
    if filter_group == "Low Pass Filters":

        filter_option = st.sidebar.selectbox(

            "Choose Filter",

            [
                "Mean Filter",
                "Median Filter",
                "Gaussian Filter"
            ]
        )

    # High Pass Filters
    elif filter_group == "High Pass Filters":

        filter_option = st.sidebar.selectbox(

            "Choose Filter",

            [
                "Laplacian Filter",
                "Sobel Filter"
            ]
        )

    # Contrast Enhancement
    elif filter_group == "Contrast Enhancement":

        filter_option = st.sidebar.selectbox(

            "Choose Filter",

            [
                "Histogram Equalization"
            ]
        )

    # Thresholding
    elif filter_group == "Thresholding":

        filter_option = st.sidebar.selectbox(

            "Choose Filter",

            [
                "Binary Threshold",
                "Adaptive Threshold"
            ]
        )

    # Morphology
    elif filter_group == "Morphology":

        filter_option = st.sidebar.selectbox(

            "Choose Filter",

            [
                "Erosion",
                "Dilation"
            ]
        )

    # Edge Detection
    else:

        filter_option = st.sidebar.selectbox(

            "Choose Filter",

            [
                "Canny Edge Detection"
            ]
        )

    # زرار Apply
    if st.sidebar.button("Apply Filter"):

        image = st.session_state.processed_image

        # Mean Filter
        if filter_option == "Mean Filter":

            st.session_state.processed_image = cv2.blur(
                image,
                (5, 5)
            )

        # Median Filter
        elif filter_option == "Median Filter":

            st.session_state.processed_image = cv2.medianBlur(
                image,
                5
            )

        # Gaussian Filter
        elif filter_option == "Gaussian Filter":

            st.session_state.processed_image = cv2.GaussianBlur(
                image,
                (5, 5),
                0
            )

        # Laplacian Filter
        elif filter_option == "Laplacian Filter":

            gray = convert_to_gray(image)

            laplacian = cv2.Laplacian(
                gray,
                cv2.CV_64F
            )

            st.session_state.processed_image = (
                cv2.convertScaleAbs(laplacian)
            )

        # Sobel Filter
        elif filter_option == "Sobel Filter":

            gray = convert_to_gray(image)

            sobel_x = cv2.Sobel(
                gray,
                cv2.CV_64F,
                1,
                0,
                ksize=3
            )

            sobel_y = cv2.Sobel(
                gray,
                cv2.CV_64F,
                0,
                1,
                ksize=3
            )

            sobel = cv2.magnitude(
                sobel_x,
                sobel_y
            )

            st.session_state.processed_image = (
                cv2.convertScaleAbs(sobel)
            )

        # Histogram Equalization
        elif filter_option == "Histogram Equalization":

            # لو جراي
            if len(image.shape) == 2:

                st.session_state.processed_image = (
                    cv2.equalizeHist(image)
                )

            # لو ملون
            else:

                ycrcb = cv2.cvtColor(
                    image,
                    cv2.COLOR_BGR2YCrCb
                )

                ycrcb[:, :, 0] = cv2.equalizeHist(
                    ycrcb[:, :, 0]
                )

                st.session_state.processed_image = (
                    cv2.cvtColor(
                        ycrcb,
                        cv2.COLOR_YCrCb2BGR
                    )
                )

        # Binary Threshold
        elif filter_option == "Binary Threshold":

            gray = convert_to_gray(image)

            _, binary = cv2.threshold(
                gray,
                127,
                255,
                cv2.THRESH_BINARY
            )

            st.session_state.processed_image = binary

        # Adaptive Threshold
        elif filter_option == "Adaptive Threshold":

            gray = convert_to_gray(image)

            adaptive = cv2.adaptiveThreshold(

                gray,
                255,
                cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                cv2.THRESH_BINARY,
                11,
                2
            )

            st.session_state.processed_image = adaptive

        # Erosion
        elif filter_option == "Erosion":

            kernel = np.ones(
                (3, 3),
                np.uint8
            )

            erosion = cv2.erode(
                image,
                kernel,
                iterations=1
            )

            st.session_state.processed_image = erosion

        # Dilation
        elif filter_option == "Dilation":

            kernel = np.ones(
                (3, 3),
                np.uint8
            )

            dilation = cv2.dilate(
                image,
                kernel,
                iterations=1
            )

            st.session_state.processed_image = dilation

        # Canny Edge Detection
        elif filter_option == "Canny Edge Detection":

            gray = convert_to_gray(image)

            canny = cv2.Canny(
                gray,
                100,
                200
            )

            st.session_state.processed_image = canny

    # عرض الصور
    col1, col2 = st.columns(2)

    # الصوره الاصليه
    with col1:

        st.subheader("Original Image")

        original_rgb = convert_to_rgb(
            st.session_state.original_image
        )

        st.image(
            original_rgb,
            use_container_width=True
        )

    # الصوره بعد المعالجه
    with col2:

        st.subheader("Processed Image")

        processed_rgb = convert_to_rgb(
            st.session_state.processed_image
        )

        st.image(
            processed_rgb,
            use_container_width=True
        )

    # الهيستوجرام
    st.subheader("Histogram")

    fig = show_histogram(
        st.session_state.processed_image
    )

    st.pyplot(fig)

    # تحميل الصوره
    st.subheader("Download Processed Image")

    processed_rgb = convert_to_rgb(
        st.session_state.processed_image
    )

    pil_image = Image.fromarray(processed_rgb)

    buffer = io.BytesIO()

    pil_image.save(
        buffer,
        format="PNG"
    )

    st.download_button(

        label="Download Image",

        data=buffer.getvalue(),

        file_name="processed_image.png",

        mime="image/png"
    )

# لو المستخدم مرفعش صوره
else:

    st.info("Please Upload An Image")