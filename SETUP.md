# Setup Guide - Photo Filter App

Follow these steps to get the app running on your system.

## Prerequisites

- Python 3.7 or higher
- Webcam (optional, for photo capture feature)
- Internet connection (for downloading stickers)

## Step 1: Install Python Dependencies

Open your terminal/command prompt and run:

```bash
pip install -r requirements.txt
```

This will install:
- `opencv-python` - For image processing and camera access
- `Pillow` - For advanced image manipulation
- `numpy` - For numerical operations on images

### Troubleshooting Installation

**On Windows:**
```bash
python -m pip install -r requirements.txt
```

**On Linux (Ubuntu/Debian):**
```bash
sudo apt-get install python3-tk
pip3 install -r requirements.txt
```

**On macOS:**
```bash
pip3 install -r requirements.txt
```

## Step 2: Download Stickers

The app needs PNG stickers with transparent backgrounds. Here's how to get them:

### Option A: Download from Icons8 (Recommended)

1. Go to https://icons8.com
2. Search for "sunglasses icon"
3. Click on a style you like
4. Select PNG format, size 256px or 512px
5. Download and save as `stickers/sunglasses.png`
6. Repeat for "hat" and "heart" icons

### Option B: Use Free Stock Sites

1. **Flaticon** (https://www.flaticon.com)
   - Search for icons
   - Download PNG format
   - Rename to match expected names

2. **Freepik** (https://www.freepik.com)
   - Filter by "transparent background"
   - Download PNG files

### Option C: Create Simple Test Stickers

For testing, you can create simple colored shapes:

```python
# Run this to create test stickers
from PIL import Image, ImageDraw

def create_test_sticker(filename, color, size=200):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse([20, 20, size-20, size-20], fill=color)
    img.save(f'stickers/{filename}')

create_test_sticker('sunglasses.png', (0, 0, 0, 200))
create_test_sticker('hat.png', (139, 69, 19, 200))
create_test_sticker('heart.png', (255, 0, 0, 200))
print("Test stickers created!")
```

## Step 3: Verify Directory Structure

Make sure your project looks like this:

```
photo_app/
├── main.py
├── camera.py
├── filters.py
├── stickers.py
├── requirements.txt
├── README.md
├── stickers/
│   ├── sunglasses.png
│   ├── hat.png
│   └── heart.png
└── output/          (will be created automatically)
```

## Step 4: Test Camera Access

Before running the full app, test if your camera works:

```bash
python camera.py
```

This will open your webcam. Press SPACE to test capture, ESC to exit.

**Camera Issues?**
- Make sure no other app is using the camera
- Try changing camera index in `camera.py`: `cv2.VideoCapture(1)` instead of `0`
- On Linux, you may need to add your user to the video group:
  ```bash
  sudo usermod -a -G video $USER
  ```

## Step 5: Run the App

```bash
python main.py
```

The GUI should open with all buttons visible.

## Quick Test Checklist

- [ ] Dependencies installed without errors
- [ ] Camera opens when clicking "Take Photo"
- [ ] Can load an image from file
- [ ] Filters apply correctly
- [ ] Stickers appear on the image
- [ ] Can save images to output folder

## Common Issues

### "No module named 'cv2'"
```bash
pip install opencv-python
```

### "No module named 'PIL'"
```bash
pip install Pillow
```

### "Camera not found"
- Check if camera is connected
- Try a different camera index (0, 1, 2)
- Close other apps using the camera

### "Sticker not found"
- Verify PNG files exist in `stickers/` folder
- Check file names match exactly (case-sensitive)
- Ensure files have `.png` extension

### Tkinter not found (Linux)
```bash
sudo apt-get install python3-tk
```

## Next Steps

Once everything works:
1. Take or load a photo
2. Experiment with different filters
3. Add stickers
4. Save your creation
5. Customize the app (see README.md)

## Getting Help

If you encounter issues:
1. Check the error message carefully
2. Verify all dependencies are installed
3. Make sure sticker files exist
4. Try the troubleshooting steps above

Enjoy your photo filter app! 📸✨
