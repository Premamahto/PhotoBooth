# 📷 Photo Filter App

A Python desktop application for capturing photos, applying filters, and adding stickers with a user-friendly GUI.

## ✨ Features

- **📸 Camera Capture**: Take photos directly from your webcam
- **📁 Load Images**: Import existing photos from your computer
- **🎨 Filters**: Apply various filters including:
  - Grayscale
  - Blur
  - Brightness
  - Vintage/Sepia
- **😎 Stickers**: Add fun PNG stickers with transparency
- **💾 Save**: Export your edited photos
- **🔄 Reset**: Revert to the original image anytime

## 🚀 Installation

1. **Clone or download this repository**

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install opencv-python pillow numpy
```

Note: `tkinter` comes pre-installed with Python on most systems.

## 📁 Project Structure

```
photo_app/
├── main.py              # Main application entry point
├── camera.py            # Webcam capture functionality
├── filters.py           # Image filter functions
├── stickers.py          # Sticker overlay functions
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── stickers/           # Sticker PNG files (create this folder)
│   ├── sunglasses.png
│   ├── hat.png
│   └── heart.png
└── output/             # Saved photos (auto-created)
```

## 🎮 Usage

1. **Run the application**:
```bash
python main.py
```

2. **Capture or load a photo**:
   - Click "📷 Take Photo" to use your webcam (press SPACE to capture)
   - Click "📁 Load Image" to open an existing photo

3. **Apply filters**:
   - Click any filter button to apply effects
   - Filters can be stacked on top of each other

4. **Add stickers**:
   - Click sticker buttons to add fun overlays
   - Multiple stickers can be added

5. **Save your creation**:
   - Click "💾 Save Image" to export
   - Photos are saved to the `output/` folder with timestamps

6. **Reset if needed**:
   - Click "🔄 Reset" to return to the original image

## 🎨 Adding Custom Stickers

1. Create a `stickers/` folder in the project directory
2. Add PNG files with transparent backgrounds
3. Name them: `sunglasses.png`, `hat.png`, `heart.png`

**Where to find stickers**:
- [Icons8](https://icons8.com) - Free icons and stickers
- [Flaticon](https://www.flaticon.com) - Large collection of free icons
- [Freepik](https://www.freepik.com) - Free graphics and stickers

**Important**: Make sure stickers have transparent backgrounds (RGBA format)!

## 🛠️ Customization

### Add More Filters

Edit `filters.py` and add new filter functions:

```python
elif filter_name == "my_filter":
    # Your filter code here
    return modified_image
```

Then add a button in `main.py`:

```python
tk.Button(filter_frame, text="🌟 My Filter", 
         command=lambda: self.apply("my_filter"), 
         width=12).grid(row=1, column=4, padx=3, pady=3)
```

### Adjust Sticker Positions

Edit the `positions` dictionary in `main.py`:

```python
positions = {
    "sunglasses": (150, 100, 0.3),  # (x, y, scale)
    "hat": (120, 20, 0.35),
    "heart": (50, 50, 0.2)
}
```

## 🔧 Advanced Features (Optional)

### Face Detection for Auto-Sticker Placement

Add face detection to automatically place stickers on faces:

```python
import cv2

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
faces = face_cascade.detectMultiScale(gray_image, 1.3, 5)

for (x, y, w, h) in faces:
    # Place sunglasses on detected face
    sticker_x = x + w//4
    sticker_y = y + h//4
```

### Real-Time Filter Preview

Modify `camera.py` to apply filters in real-time before capture.

## 🐛 Troubleshooting

**Camera not working?**
- Make sure your webcam is connected and not in use by another application
- Try changing the camera index: `cv2.VideoCapture(1)` instead of `0`

**Stickers not showing?**
- Verify the `stickers/` folder exists
- Check that PNG files have transparent backgrounds
- Ensure file names match exactly (case-sensitive)

**Import errors?**
- Reinstall dependencies: `pip install --upgrade -r requirements.txt`
- On Linux, you may need: `sudo apt-get install python3-tk`

## 📝 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork, modify, and improve this project! Some ideas:
- Add more filters (cartoon, sketch, HDR)
- Implement drag-and-drop sticker positioning
- Add text overlay functionality
- Create filter intensity sliders
- Add undo/redo functionality

## 📧 Support

If you encounter issues or have questions, please check the troubleshooting section or create an issue in the repository.

---

**Happy photo editing! 📸✨**
