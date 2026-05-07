"""
Sticker module for adding PNG stickers with transparency to images
"""
import cv2
import numpy as np
from PIL import Image


def add_sticker(base_img, sticker_path, x=50, y=50, scale=0.3):
    """
    Add a PNG sticker with transparency to an image
    
    Args:
        base_img: Base OpenCV image (BGR format)
        sticker_path: Path to PNG sticker file with alpha channel
        x: X position to place sticker
        y: Y position to place sticker
        scale: Scale factor for sticker size (0.0 to 1.0)
        
    Returns:
        Image with sticker applied
    """
    try:
        # Load sticker with alpha channel
        sticker = Image.open(sticker_path).convert("RGBA")
        
        # Resize sticker
        w = int(sticker.width * scale)
        h = int(sticker.height * scale)
        sticker = sticker.resize((w, h), Image.Resampling.LANCZOS)
        
        # Convert base image to PIL RGBA
        base = Image.fromarray(cv2.cvtColor(base_img, cv2.COLOR_BGR2RGB)).convert("RGBA")
        
        # Ensure sticker fits within image bounds
        if x + w > base.width:
            x = base.width - w
        if y + h > base.height:
            y = base.height - h
        if x < 0:
            x = 0
        if y < 0:
            y = 0
        
        # Paste sticker using its own alpha channel as mask
        base.paste(sticker, (x, y), sticker)
        
        # Convert back to OpenCV format (BGR)
        return cv2.cvtColor(np.array(base.convert("RGB")), cv2.COLOR_RGB2BGR)
    
    except Exception as e:
        print(f"Error adding sticker: {e}")
        return base_img


def add_sticker_centered(base_img, sticker_path, scale=0.3):
    """
    Add a sticker centered on the image
    
    Args:
        base_img: Base OpenCV image
        sticker_path: Path to sticker file
        scale: Scale factor for sticker
        
    Returns:
        Image with centered sticker
    """
    try:
        sticker = Image.open(sticker_path).convert("RGBA")
        w = int(sticker.width * scale)
        h = int(sticker.height * scale)
        
        # Calculate center position
        img_h, img_w = base_img.shape[:2]
        x = (img_w - w) // 2
        y = (img_h - h) // 2
        
        return add_sticker(base_img, sticker_path, x, y, scale)
    
    except Exception as e:
        print(f"Error adding centered sticker: {e}")
        return base_img
