"""
Setup Verification Script
Run this to check if everything is ready to use the Photo Filter App
"""
import sys
import os


def check_python_version():
    """Check if Python version is 3.7+"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 7:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor} - Need 3.7 or higher")
        return False


def check_dependencies():
    """Check if required packages are installed"""
    packages = {
        'cv2': 'opencv-python',
        'PIL': 'Pillow',
        'numpy': 'numpy',
        'tkinter': 'tkinter (built-in)'
    }
    
    all_ok = True
    for module, package in packages.items():
        try:
            __import__(module)
            print(f"✅ {package} - Installed")
        except ImportError:
            print(f"❌ {package} - NOT INSTALLED")
            all_ok = False
    
    return all_ok


def check_directories():
    """Check if required directories exist"""
    dirs = ['stickers', 'output']
    all_ok = True
    
    for directory in dirs:
        if os.path.exists(directory):
            print(f"✅ {directory}/ directory - Exists")
        else:
            print(f"⚠️  {directory}/ directory - Missing (will be auto-created)")
    
    return True


def check_stickers():
    """Check if sticker files exist"""
    stickers = ['sunglasses.png', 'hat.png', 'heart.png']
    found = 0
    
    for sticker in stickers:
        path = os.path.join('stickers', sticker)
        if os.path.exists(path):
            print(f"✅ {sticker} - Found")
            found += 1
        else:
            print(f"⚠️  {sticker} - Not found")
    
    if found == 0:
        print("\n💡 Tip: Run 'python create_test_stickers.py' to create test stickers")
        return False
    elif found < len(stickers):
        print("\n💡 Some stickers missing, but app will still work")
        return True
    else:
        return True


def check_camera():
    """Check if camera is accessible"""
    try:
        import cv2
        cam = cv2.VideoCapture(0)
        if cam.isOpened():
            print("✅ Camera - Accessible")
            cam.release()
            return True
        else:
            print("⚠️  Camera - Not accessible (you can still load images)")
            return True
    except Exception as e:
        print(f"⚠️  Camera - Could not test ({str(e)})")
        return True


def main():
    print("=" * 60)
    print("Photo Filter App - Setup Verification")
    print("=" * 60)
    print()
    
    print("Checking Python version...")
    python_ok = check_python_version()
    print()
    
    print("Checking dependencies...")
    deps_ok = check_dependencies()
    print()
    
    print("Checking directories...")
    dirs_ok = check_directories()
    print()
    
    print("Checking stickers...")
    stickers_ok = check_stickers()
    print()
    
    print("Checking camera...")
    camera_ok = check_camera()
    print()
    
    print("=" * 60)
    if python_ok and deps_ok:
        print("✅ READY TO USE!")
        print()
        print("Run the app with: python main.py")
        if not stickers_ok:
            print()
            print("Optional: Create test stickers first:")
            print("  python create_test_stickers.py")
    else:
        print("❌ SETUP INCOMPLETE")
        print()
        if not deps_ok:
            print("Install dependencies with:")
            print("  pip install -r requirements.txt")
    print("=" * 60)


if __name__ == "__main__":
    main()
