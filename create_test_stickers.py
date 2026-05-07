"""
Helper script to create simple test stickers
Run this if you don't have sticker PNG files yet
"""
from PIL import Image, ImageDraw
import os


def create_sunglasses_sticker():
    """Create a simple sunglasses sticker"""
    size = 300
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Left lens
    draw.ellipse([20, 100, 120, 180], fill=(0, 0, 0, 220), outline=(0, 0, 0, 255), width=3)
    # Right lens
    draw.ellipse([180, 100, 280, 180], fill=(0, 0, 0, 220), outline=(0, 0, 0, 255), width=3)
    # Bridge
    draw.rectangle([120, 135, 180, 145], fill=(0, 0, 0, 255))
    # Left arm
    draw.rectangle([15, 135, 25, 145], fill=(0, 0, 0, 255))
    # Right arm
    draw.rectangle([275, 135, 285, 145], fill=(0, 0, 0, 255))
    
    img.save('stickers/sunglasses.png')
    print("✓ Created sunglasses.png")


def create_hat_sticker():
    """Create a simple hat sticker"""
    size = 300
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Hat brim
    draw.ellipse([30, 150, 270, 200], fill=(139, 69, 19, 255))
    # Hat top
    draw.rectangle([80, 50, 220, 160], fill=(101, 67, 33, 255))
    # Hat band
    draw.rectangle([75, 140, 225, 165], fill=(0, 0, 0, 255))
    
    img.save('stickers/hat.png')
    print("✓ Created hat.png")


def create_heart_sticker():
    """Create a simple heart sticker"""
    size = 300
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Create heart shape using circles and polygon
    # Left circle
    draw.ellipse([50, 80, 150, 180], fill=(255, 0, 100, 255))
    # Right circle
    draw.ellipse([150, 80, 250, 180], fill=(255, 0, 100, 255))
    # Bottom triangle
    draw.polygon([(50, 130), (250, 130), (150, 250)], fill=(255, 0, 100, 255))
    
    img.save('stickers/heart.png')
    print("✓ Created heart.png")


def create_star_sticker():
    """Create a bonus star sticker"""
    size = 300
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Simple star shape
    points = [
        (150, 30),   # top
        (180, 120),  # right inner
        (270, 120),  # right outer
        (200, 180),  # right bottom inner
        (230, 270),  # right bottom outer
        (150, 220),  # bottom center
        (70, 270),   # left bottom outer
        (100, 180),  # left bottom inner
        (30, 120),   # left outer
        (120, 120),  # left inner
    ]
    draw.polygon(points, fill=(255, 215, 0, 255), outline=(255, 165, 0, 255), width=3)
    
    img.save('stickers/star.png')
    print("✓ Created star.png (bonus!)")


if __name__ == "__main__":
    print("Creating test stickers...")
    print()
    
    # Create stickers directory if it doesn't exist
    os.makedirs('stickers', exist_ok=True)
    
    create_sunglasses_sticker()
    create_hat_sticker()
    create_heart_sticker()
    create_star_sticker()
    
    print()
    print("✅ All test stickers created successfully!")
    print("📁 Check the 'stickers/' folder")
    print()
    print("Note: These are simple test stickers.")
    print("For better quality, download PNG stickers from:")
    print("  • https://icons8.com")
    print("  • https://flaticon.com")
    print("  • https://freepik.com")
