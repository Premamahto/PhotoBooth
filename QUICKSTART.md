# 🚀 Quick Start Guide

Get the Photo Filter App running in 3 minutes!

## Step 1: Install Dependencies (1 minute)

Open your terminal in this folder and run:

```bash
pip install -r requirements.txt
```

## Step 2: Create Test Stickers (30 seconds)

Run the helper script to create simple test stickers:

```bash
python create_test_stickers.py
```

This creates basic stickers so you can test the app immediately.

## Step 3: Run the App! (30 seconds)

```bash
python main.py
```

## 🎮 Try It Out

1. **Click "📷 Take Photo"** - Your webcam will open
   - Press **SPACE** to capture
   - Press **ESC** to cancel

2. **Or click "📁 Load Image"** - Open an existing photo

3. **Apply filters** - Click any filter button:
   - ⚫ Grayscale
   - 🌫️ Blur
   - ☀️ Brightness
   - 🌅 Vintage

4. **Add stickers** - Click sticker buttons:
   - 😎 Sunglasses
   - 🎩 Hat
   - ❤️ Heart

5. **Save your creation** - Click "💾 Save Image"
   - Photos save to the `output/` folder

6. **Reset anytime** - Click "🔄 Reset" to start over

## 🎨 Next Steps

- Download better stickers from [Icons8](https://icons8.com) or [Flaticon](https://flaticon.com)
- Replace the test stickers in the `stickers/` folder
- Customize filters in `filters.py`
- Add more features!

## ⚠️ Troubleshooting

**Camera not working?**
```bash
# Test camera separately
python camera.py
```

**Missing dependencies?**
```bash
pip install opencv-python pillow numpy
```

**Stickers not showing?**
- Make sure you ran `python create_test_stickers.py`
- Check that `stickers/` folder has PNG files

---

**That's it! Have fun editing photos! 📸✨**
