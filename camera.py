"""
Camera module for capturing photos from webcam
"""
import cv2


def capture_photo():
    """
    Capture a photo from the default webcam
    Returns the captured frame or None if failed
    """
    cam = cv2.VideoCapture(0)
    
    if not cam.isOpened():
        print("Error: Could not open camera")
        return None
    
    print("Camera opened. Press SPACE to capture, ESC to cancel")
    
    while True:
        ret, frame = cam.read()
        
        if not ret:
            print("Error: Failed to read frame")
            break
        
        # Display instructions on frame
        cv2.putText(frame, "Press SPACE to capture, ESC to cancel", 
                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        cv2.imshow("Camera - Press SPACE to capture", frame)
        
        key = cv2.waitKey(1)
        
        if key == 32:  # SPACE key
            cam.release()
            cv2.destroyAllWindows()
            print("Photo captured!")
            return frame
        elif key == 27:  # ESC key
            cam.release()
            cv2.destroyAllWindows()
            print("Capture cancelled")
            return None
    
    cam.release()
    cv2.destroyAllWindows()
    return None
