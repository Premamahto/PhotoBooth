"""
Image filter functions
Apply various filters to images including grayscale, blur, brightness, and vintage
"""
import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter


def apply_filter(image, filter_name):
    """
    Apply a filter to an image
    
    Args:
        image: OpenCV image (BGR format)
        filter_name: Name of the filter to apply
        
    Returns:
        Filtered image
    """
    if filter_name == "grayscale":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        # Convert back to BGR for consistency
        return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
    
    elif filter_name == "blur":
        return cv2.GaussianBlur(image, (15, 15), 0)
    
    elif filter_name == "brightness":
        # Convert to PIL for brightness adjustment
        pil_img = Image.fromarray(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
        enhancer = ImageEnhance.Brightness(pil_img)
        bright = enhancer.enhance(1.5)  # 1.5x brighter
        # Convert back to OpenCV format
        return cv2.cvtColor(np.array(bright), cv2.COLOR_RGB2BGR)
    
    elif filter_name == "vintage":
        # Apply sepia-like tone for vintage effect
        sepia = np.array([[0.272, 0.534, 0.131],
                         [0.349, 0.686, 0.168],
                         [0.393, 0.769, 0.189]])
        result = cv2.transform(image, sepia)
        return np.clip(result, 0, 255).astype(np.uint8)
    
    elif filter_name == "sharpen":
        # Sharpen filter using kernel
        kernel = np.array([[-1, -1, -1],
                          [-1,  9, -1],
                          [-1, -1, -1]])
        return cv2.filter2D(image, -1, kernel)
    
    elif filter_name == "edge":
        # Edge detection using Canny
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 100, 200)
        return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    
    elif filter_name == "invert":
        # Invert colors
        return cv2.bitwise_not(image)
    
    # Return original image if filter not recognized
    return image


def apply_contrast(image, factor=1.5):
    """
    Adjust image contrast
    
    Args:
        image: OpenCV image
        factor: Contrast factor (1.0 = no change, >1.0 = more contrast)
    """
    pil_img = Image.fromarray(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    enhancer = ImageEnhance.Contrast(pil_img)
    result = enhancer.enhance(factor)
    return cv2.cvtColor(np.array(result), cv2.COLOR_RGB2BGR)


def apply_saturation(image, factor=1.5):
    """
    Adjust image saturation
    
    Args:
        image: OpenCV image
        factor: Saturation factor (1.0 = no change, >1.0 = more saturated)
    """
    pil_img = Image.fromarray(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    enhancer = ImageEnhance.Color(pil_img)
    result = enhancer.enhance(factor)
    return cv2.cvtColor(np.array(result), cv2.COLOR_RGB2BGR)
