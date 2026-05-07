# Stickers Folder

Place your PNG sticker files here with transparent backgrounds.

## Required Stickers

The app expects these sticker files:
- `sunglasses.png` - Sunglasses sticker
- `hat.png` - Hat sticker  
- `heart.png` - Heart sticker

## Where to Get Stickers

### Free Sticker Resources:
1. **Icons8** - https://icons8.com
   - Search for "sunglasses", "hat", "heart"
   - Download as PNG with transparent background
   
2. **Flaticon** - https://www.flaticon.com
   - Huge collection of free icons
   - Make sure to download PNG format
   
3. **Freepik** - https://www.freepik.com
   - Free graphics and stickers
   - Filter by "transparent background"

## Important Notes

- Stickers MUST be PNG format with alpha channel (transparency)
- Recommended size: 200-500px width/height
- The app will automatically resize them
- You can add more stickers by:
  1. Adding PNG files to this folder
  2. Updating `main.py` to add new buttons
  3. Adding position info in the `positions` dictionary

## Creating Your Own Stickers

You can create custom stickers using:
- **GIMP** (free) - Export as PNG with alpha channel
- **Photoshop** - Save as PNG-24 with transparency
- **Online tools** - Remove.bg to remove backgrounds from images

## Testing Stickers

To test if your sticker has proper transparency:
1. Open it in an image viewer
2. The background should be checkered/transparent, not white
3. If you see a white background, the sticker won't blend properly
