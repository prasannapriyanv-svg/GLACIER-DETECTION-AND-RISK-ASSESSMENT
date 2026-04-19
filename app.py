# import streamlit as st
# from ultralytics import YOLO
# import cv2
# import numpy as np
# import tempfile
# import os

# # Load YOLO segmentation model
# model = YOLO("bestglacier.pt")  # Adjust the path if needed

# def get_binary_mask(image_path):
#     # Run inference on the input image
#     results = model.predict(source=image_path, save=True)

#     # Create an empty mask (black background)
#     img = cv2.imread(image_path)
#     binary_mask = np.zeros(img.shape[:2], dtype=np.uint8)

#     # Process each detection result
#     for r in results:
#         # Iterate each object contour (multiple detections per image)
#         for c in r:
#             # Extract contour from detection mask
#             contour = c.masks.xy.pop().astype(np.int32).reshape(-1, 1, 2)

#             # Draw the contour on the binary mask
#             cv2.drawContours(binary_mask, [contour], -1, 255, thickness=cv2.FILLED)

#     return binary_mask

# def calculate_growth_and_overlay(image_path1, image_path2):
#     # Generate binary masks for both images
#     mask1 = get_binary_mask(image_path1)
#     mask2 = get_binary_mask(image_path2)

#     # Resize mask2 to match the dimensions of mask1
#     if mask1.shape != mask2.shape:
#         mask2 = cv2.resize(mask2, (mask1.shape[1], mask1.shape[0]), interpolation=cv2.INTER_NEAREST)

#     # Load original images for visualization
#     image1 = cv2.imread(image_path1)
#     image2 = cv2.imread(image_path2)

#     # Calculate intersection and growth masks
#     intersection_mask = cv2.bitwise_and(mask1, mask2)
#     growth_mask = cv2.bitwise_and(mask2, cv2.bitwise_not(mask1))

#     # Overlay masks on the second image
#     intersection_color = (0, 255, 0)  # Green for consistent avalanche area
#     growth_color = (0, 0, 255)        # Red for new avalanche growth

#     # Apply overlays to the second image
#     image2_with_intersection = overlay_mask_on_image(image2, intersection_mask, intersection_color, alpha=0.5)
#     image2_with_growth = overlay_mask_on_image(image2_with_intersection, growth_mask, growth_color, alpha=0.5)

#     # Calculate area statistics
#     total_area_mask1 = np.sum(mask1 == 255)
#     total_area_mask2 = np.sum(mask2 == 255)
#     intersection_area = np.sum(intersection_mask == 255)
#     growth_area = np.sum(growth_mask == 255)

#     # Calculate growth percentage
#     if total_area_mask1 > 0:
#         growth_percentage = (growth_area / total_area_mask1) * 100
#     else:
#         growth_percentage = 0

#     return image2_with_growth, total_area_mask1, total_area_mask2, intersection_area, growth_area, growth_percentage

# def overlay_mask_on_image(image, mask, color, alpha=0.5):
#     """Overlays a mask on an image with specified color and transparency."""
#     # Resize mask to match the image dimensions if needed
#     if mask.shape[:2] != image.shape[:2]:
#         mask = cv2.resize(mask, (image.shape[1], image.shape[0]), interpolation=cv2.INTER_NEAREST)
    
#     # Create a colored mask with the same dimensions as the image
#     colored_mask = np.zeros_like(image)
#     colored_mask[mask == 255] = color
    
#     # Apply the overlay with specified transparency
#     return cv2.addWeighted(colored_mask, alpha, image, 1 - alpha, 0)

# # Streamlit app layout
# st.title("Avalanche Growth Detection")
# st.write("Upload two images to analyze avalanche growth.")

# # Upload two images
# uploaded_image1 = st.file_uploader("Choose the first image", type=["jpg", "jpeg", "png"])
# uploaded_image2 = st.file_uploader("Choose the second image", type=["jpg", "jpeg", "png"])

# if uploaded_image1 and uploaded_image2:
#     # Save uploaded images to temporary files
#     with tempfile.NamedTemporaryFile(delete=False) as tmp1:
#         tmp1.write(uploaded_image1.read())
#         image_path1 = tmp1.name
#     with tempfile.NamedTemporaryFile(delete=False) as tmp2:
#         tmp2.write(uploaded_image2.read())
#         image_path2 = tmp2.name

#     # Run the analysis and get results
#     result_image, area1, area2, intersection, growth, growth_percent = calculate_growth_and_overlay(uploaded_image1.name, uploaded_image2.name)

#     # Display results
#     st.image(result_image, channels="BGR", caption="Growth and Intersection Overlay")
#     st.write("Total avalanche area in first image:", area1)
#     st.write("Total avalanche area in second image:", area2)
#     st.write("Intersection area (consistent avalanche):", intersection)
#     st.write("New growth area:", growth)
#     st.write("Growth percentage from first to second image:", growth_percent)

#     # Clean up temporary files
#     os.remove(image_path1)
#     os.remove(image_path2)
# import streamlit as st
# from ultralytics import YOLO
# import cv2
# import numpy as np
# import tempfile
# import os

# # Sidebar with project information
# st.sidebar.markdown("""
# # Glacier Growth Detection❄️
# This application analyzes glacier images to detect and quantify **glacier growth** over time using **YOLO segmentation models**.

# ### Project Overview
# - **Objective**: Detect and measure changes in glacier areas between two images to assess growth.
# - **Technology Used**: YOLO segmentation, OpenCV, and Streamlit.
# - **How It Works**:
#   1. **Image Upload**: Upload two images for comparison.
#   2. **Detection**: The model identifies glacier regions in both images.
#   3. **Analysis**: The app overlays growth and consistent areas, providing stats on changes.

# ### Key Features
# - **Detection Overlays**: Visualize glacier areas in each image.
# - **Growth Measurement**: Quantifies glacier growth as a percentage.
# - **Interactive Interface**: Upload images, view detection overlays, and analyze results.

# ### About YOLO Segmentation
# YOLO (You Only Look Once) is a real-time object detection model. This application leverages **YOLO's segmentation capabilities** to identify and analyze glacier areas precisely.

# ### Instructions
# 1. **Upload Two Images** in the main interface.
# 2. **View Detection Overlays** and analyze the **growth overlay**.
# 3. Check **Area Statistics** for quantified results.

# Developed to assist in **glacier monitoring** and **environmental impact analysis** for researchers and analysts.
# """)


# # Load YOLO segmentation model
# model = YOLO("bestglacier.pt")  # Adjust the path if needed

# def get_detection_overlay(image_path):
#     # Run inference on the input image
#     results = model.predict(source=image_path, save=True)

#     # Load the original image for overlay
#     image = cv2.imread(image_path)
#     overlay = image.copy()

#     # Create mask and overlay detections
#     for r in results:
#         for c in r:
#             # Extract contour from detection mask
#             contour = c.masks.xy.pop().astype(np.int32).reshape(-1, 1, 2)
#             # Draw contours on the overlay image
#             cv2.drawContours(overlay, [contour], -1, (0, 255, 0), thickness=cv2.FILLED)  # Green contour for detection

#     return overlay

# def get_binary_mask(image_path):
#     # Run inference on the input image
#     results = model.predict(source=image_path, save=True)

#     # Create an empty mask (black background)
#     img = cv2.imread(image_path)
#     binary_mask = np.zeros(img.shape[:2], dtype=np.uint8)

#     # Process each detection result
#     for r in results:
#         for c in r:
#             # Extract contour from detection mask
#             contour = c.masks.xy.pop().astype(np.int32).reshape(-1, 1, 2)

#             # Draw the contour on the binary mask
#             cv2.drawContours(binary_mask, [contour], -1, 255, thickness=cv2.FILLED)

#     return binary_mask

# def calculate_growth_and_overlay(image_path1, image_path2):
#     # Generate binary masks for both images
#     mask1 = get_binary_mask(image_path1)
#     mask2 = get_binary_mask(image_path2)

#     # Resize mask2 to match the dimensions of mask1
#     if mask1.shape != mask2.shape:
#         mask2 = cv2.resize(mask2, (mask1.shape[1], mask1.shape[0]), interpolation=cv2.INTER_NEAREST)

#     # Load original images for visualization
#     image1 = cv2.imread(image_path1)
#     image2 = cv2.imread(image_path2)

#     # Calculate intersection and growth masks
#     intersection_mask = cv2.bitwise_and(mask1, mask2)
#     growth_mask = cv2.bitwise_and(mask2, cv2.bitwise_not(mask1))

#     # Overlay masks on the second image
#     intersection_color = (0, 255, 0)  # Green for consistent avalanche area
#     growth_color = (0, 0, 255)        # Red for new avalanche growth

#     # Apply overlays to the second image
#     image2_with_intersection = overlay_mask_on_image(image2, intersection_mask, intersection_color, alpha=0.5)
#     image2_with_growth = overlay_mask_on_image(image2_with_intersection, growth_mask, growth_color, alpha=0.5)

#     # Calculate area statistics
#     total_area_mask1 = np.sum(mask1 == 255)
#     total_area_mask2 = np.sum(mask2 == 255)
#     intersection_area = np.sum(intersection_mask == 255)
#     growth_area = np.sum(growth_mask == 255)

#     # Calculate growth percentage
#     if total_area_mask1 > 0:
#         growth_percentage = (growth_area / total_area_mask1) * 100
#     else:
#         growth_percentage = 0

#     return image2_with_growth, total_area_mask1, total_area_mask2, intersection_area, growth_area, growth_percentage

# def overlay_mask_on_image(image, mask, color, alpha=0.5):
#     """Overlays a mask on an image with specified color and transparency."""
#     # Resize mask to match the image dimensions if needed
#     if mask.shape[:2] != image.shape[:2]:
#         mask = cv2.resize(mask, (image.shape[1], image.shape[0]), interpolation=cv2.INTER_NEAREST)
    
#     # Create a colored mask with the same dimensions as the image
#     colored_mask = np.zeros_like(image)
#     colored_mask[mask == 255] = color
    
#     # Apply the overlay with specified transparency
#     return cv2.addWeighted(colored_mask, alpha, image, 1 - alpha, 0)

# # Streamlit app layout
# st.title("Glacier Growth Detection")
# st.write("Upload two images to analyze Glacier growth.")

# # Create two columns for image upload
# col1, col2 = st.columns(2)

# with col1:
#     uploaded_image1 = st.file_uploader("Choose the first image", type=["jpg", "jpeg", "png"])
#     if uploaded_image1:
#         image1 = cv2.imdecode(np.frombuffer(uploaded_image1.read(), np.uint8), cv2.IMREAD_COLOR)
#         st.image(image1, channels="BGR", caption="First Image")

# with col2:
#     uploaded_image2 = st.file_uploader("Choose the second image", type=["jpg", "jpeg", "png"])
#     if uploaded_image2:
#         image2 = cv2.imdecode(np.frombuffer(uploaded_image2.read(), np.uint8), cv2.IMREAD_COLOR)
#         st.image(image2, channels="BGR", caption="Second Image")

# # Process images if both are uploaded
# if uploaded_image1 and uploaded_image2:
#     # Save uploaded images to temporary files
#     with tempfile.NamedTemporaryFile(delete=False) as tmp1:
#         tmp1.write(uploaded_image1.read())
#         image_path1 = tmp1.name
#     with tempfile.NamedTemporaryFile(delete=False) as tmp2:
#         tmp2.write(uploaded_image2.read())
#         image_path2 = tmp2.name

#     # Get detection overlays for both images
#     detection_overlay1 = get_detection_overlay(uploaded_image1.name)
#     detection_overlay2 = get_detection_overlay(uploaded_image2.name)

#     # Run the analysis and get results
#     result_image, area1, area2, intersection, growth, growth_percent = calculate_growth_and_overlay(uploaded_image1.name, uploaded_image2.name)

#     # Display detection overlays and result
#     col3, col4= st.columns(2)
#     with col3:
#         st.image(detection_overlay1, channels="BGR", caption="Detections on First Image")
#     with col4:
#         st.image(detection_overlay2, channels="BGR", caption="Detections on Second Image")
#     col5, col6= st.columns(2)
#     with col5:
#         st.success("Growth and Intersection Overlay")
#         st.image(result_image, channels="BGR", caption="Growth and Intersection Overlay")
#     with col6:
#         st.success("Display area statistics")
#         st.info(f"Total glacier area in first image: {area1}")
#         st.info(f"Total glacier area in second image: {area2}")
#         st.info(f"Intersection area (consistent glacier): {intersection}")
#         st.info(f"New growth area: {growth}")
#         st.info(f"Growth percentage from first to second image:{growth_percent}")

#     # Clean up temporary files
#     os.remove(image_path1)
#     os.remove(image_path2)
import streamlit as st
from ultralytics import YOLO
import cv2
import numpy as np
import tempfile
import os
import pygame

# Initialize pygame mixer
pygame.mixer.init()

# Sidebar with project information
st.sidebar.markdown("""
# Glacier Growth Detection❄️
This application analyzes glacier images to detect and quantify **glacier growth** over time using **YOLO segmentation models**.

### Project Overview
- **Objective**: Detect and measure changes in glacier areas between two images to assess growth.
- **Technology Used**: YOLO segmentation, OpenCV, and Streamlit.
- **How It Works**:
  1. **Image Upload**: Upload two images for comparison.
  2. **Detection**: The model identifies glacier regions in both images.
  3. **Analysis**: The app overlays growth and consistent areas, providing stats on changes.

### Key Features
- **Detection Overlays**: Visualize glacier areas in each image.
- **Growth Measurement**: Quantifies glacier growth as a percentage.
- **Risk Assessment**: Displays if glacier status is "increasing" or "decreasing" and assesses if it's "risky" or "not risky" based on growth.
- **Interactive Interface**: Upload images, view detection overlays, and analyze results.

Developed to assist in **glacier monitoring** and **environmental impact analysis** for researchers and analysts.
""")

# Load YOLO segmentation model
model = YOLO(r"c:/Users/91781/Downloads/PROJECT GLACIER/Glacier Growth Detection and Risk Assessment System Using YOLO Segmentation and Computer Vision Technology/Glacier Lake-/Glacier Lake/bestglacier.pt")  # Fixed absolute path

def get_detection_overlay(image_path):
    results = model.predict(source=image_path, save=True)
    image = cv2.imread(image_path)
    overlay = image.copy()

    for r in results:
        for c in r:
            contour = c.masks.xy.pop().astype(np.int32).reshape(-1, 1, 2)
            cv2.drawContours(overlay, [contour], -1, (0, 255, 0), thickness=cv2.FILLED)

    return overlay

def get_binary_mask(image_path):
    results = model.predict(source=image_path, save=True)
    img = cv2.imread(image_path)
    binary_mask = np.zeros(img.shape[:2], dtype=np.uint8)

    for r in results:
        for c in r:
            contour = c.masks.xy.pop().astype(np.int32).reshape(-1, 1, 2)
            cv2.drawContours(binary_mask, [contour], -1, 255, thickness=cv2.FILLED)

    return binary_mask

def calculate_growth_and_overlay(image_path1, image_path2):
    mask1 = get_binary_mask(image_path1)
    mask2 = get_binary_mask(image_path2)

    if mask1.shape != mask2.shape:
        mask2 = cv2.resize(mask2, (mask1.shape[1], mask1.shape[0]), interpolation=cv2.INTER_NEAREST)

    image1 = cv2.imread(image_path1)
    image2 = cv2.imread(image_path2)

    intersection_mask = cv2.bitwise_and(mask1, mask2)
    growth_mask = cv2.bitwise_and(mask2, cv2.bitwise_not(mask1))

    intersection_color = (0, 255, 0)
    growth_color = (0, 0, 255)

    image2_with_intersection = overlay_mask_on_image(image2, intersection_mask, intersection_color, alpha=0.5)
    image2_with_growth = overlay_mask_on_image(image2_with_intersection, growth_mask, growth_color, alpha=0.5)

    total_area_mask1 = np.sum(mask1 == 255)
    total_area_mask2 = np.sum(mask2 == 255)
    intersection_area = np.sum(intersection_mask == 255)
    net_growth_area = total_area_mask2 - total_area_mask1

    growth_area = np.sum(growth_mask == 255)

    if total_area_mask1 > 0:
        growth_percentage = (net_growth_area / total_area_mask1) * 100
    else:
        growth_percentage = 0

    growth_status = "Increasing" if net_growth_area > 0 else "Decreasing"
    risk_level = "Risky" if growth_percentage > 10 else "Not Risky"  # Adjust threshold as needed

    return image2_with_growth, total_area_mask1, total_area_mask2, intersection_area, growth_area, growth_percentage, growth_status, risk_level

def overlay_mask_on_image(image, mask, color, alpha=0.5):
    if mask.shape[:2] != image.shape[:2]:
        mask = cv2.resize(mask, (image.shape[1], image.shape[0]), interpolation=cv2.INTER_NEAREST)
    
    colored_mask = np.zeros_like(image)
    colored_mask[mask == 255] = color
    
    return cv2.addWeighted(colored_mask, alpha, image, 1 - alpha, 0)

st.title("Glacier Growth Detection")
st.write("Upload two images to analyze Glacier growth.")

col1, col2 = st.columns(2)

with col1:
    uploaded_image1 = st.file_uploader("Choose the first image", type=["jpg", "jpeg", "png"])
    if uploaded_image1:
        image1_bytes = uploaded_image1.getvalue()
        image1 = cv2.imdecode(np.frombuffer(image1_bytes, np.uint8), cv2.IMREAD_COLOR)
        st.image(image1, channels="BGR", caption="First Image")

with col2:
    uploaded_image2 = st.file_uploader("Choose the second image", type=["jpg", "jpeg", "png"])
    if uploaded_image2:
        image2_bytes = uploaded_image2.getvalue()
        image2 = cv2.imdecode(np.frombuffer(image2_bytes, np.uint8), cv2.IMREAD_COLOR)
        st.image(image2, channels="BGR", caption="Second Image")

if uploaded_image1 and uploaded_image2:
    with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as tmp1:
        tmp1.write(uploaded_image1.getvalue())
        tmp1.flush()
        image_path1 = tmp1.name
    with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as tmp2:
        tmp2.write(uploaded_image2.getvalue())
        tmp2.flush()
        image_path2 = tmp2.name

    detection_overlay1 = get_detection_overlay(image_path1)
    detection_overlay2 = get_detection_overlay(image_path2)

    result_image, area1, area2, intersection, growth, growth_percent, growth_status, risk_level = calculate_growth_and_overlay(image_path1, image_path2)

    col3, col4 = st.columns(2)
    with col3:
        st.image(detection_overlay1, channels="BGR", caption="Detections on First Image")
    with col4:
        st.image(detection_overlay2, channels="BGR", caption="Detections on Second Image")
    
    col5, col6 = st.columns(2)
    with col5:
        st.success("Growth and Intersection Overlay")
        st.image(result_image, channels="BGR", caption="Growth and Intersection Overlay")
    with col6:
        st.success("Display area statistics")
        st.info(f"Total glacier area in first image: {area1}")
        st.info(f"Total glacier area in second image: {area2}")
        st.info(f"Intersection area (consistent glacier): {intersection}")
        net_growth_area = area2 - area1
        st.info(f"New growth area: {net_growth_area}")
        st.info(f"Growth percentage from first to second image: {growth_percent:.2f}%")
        if growth_status == "Increasing":
            st.error(f"Growth Status: {growth_status}")
        else:
            st.info(f"Growth Status: {growth_status}")
        if risk_level == "Risky":
            st.error(f"Risk Level: {risk_level}")
            pygame.mixer.music.load(r"c:/Users/91781/Downloads/PROJECT GLACIER/Glacier Growth Detection and Risk Assessment System Using YOLO Segmentation and Computer Vision Technology/Glacier Lake-/Glacier Lake/siren.mp3")
            pygame.mixer.music.play()
        else:
            st.info(f"Risk Level: {risk_level}")

    os.remove(image_path1)
    os.remove(image_path2)
