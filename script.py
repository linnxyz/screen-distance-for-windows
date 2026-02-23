import cv2
import numpy as np
import time

# 1. Setup
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Load PNG
img_path = 'warning.png'
warning_icon = cv2.imread(img_path)

REAL_FACE_WIDTH = 14 
FOCAL_LENGTH = 500 
ALERT_THRESHOLD = 40 

cap = cv2.VideoCapture(0)
window_name = "EyeCare"
alert_active = False

while cap.isOpened():
    success, frame = cap.read()
    if not success: break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(80, 80))

    is_too_close = False
    if len(faces) > 0:
        _, _, w, _ = max(faces, key=lambda f: f[2] * f[3])
        dist = (REAL_FACE_WIDTH * FOCAL_LENGTH) / w
        if dist < ALERT_THRESHOLD:
            time.sleep(5)
            if dist < ALERT_THRESHOLD:
                is_too_close = True

    if is_too_close:
        # Get screen/frame dimensions
        bg_h, bg_w, _ = frame.shape
        
        if not alert_active:
            cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
            cv2.setWindowProperty(window_name, cv2.WND_PROP_TOPMOST, 1)
            cv2.setWindowProperty(window_name, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
            alert_active = True
        
        # Create the white background
        alert_img = np.full((bg_h, bg_w, 3), (21, 21, 21), dtype=np.uint8)

        if warning_icon is not None:
            # --- SMART RESIZE LOGIC ---
            # We want the icon to fit inside the screen with some padding
            max_h, max_w = int(bg_h * 0.8), int(bg_w * 0.8)
            h_orig, w_orig = warning_icon.shape[:2]
            
            # Calculate scaling factor to fit within max dimensions
            scaling_factor = min(max_h/h_orig, max_w/w_orig)
            
            new_w = int(w_orig * scaling_factor)
            new_h = int(h_orig * scaling_factor)
            
            # Resize the icon for this frame's specific background size
            resized_icon = cv2.resize(warning_icon, (new_w, new_h))
            
            # Recalculate centering offsets
            y_offset = (bg_h - new_h) // 2
            x_offset = (bg_w - new_w) // 2

            # Place the PNG safely
            alert_img[y_offset:y_offset+new_h, x_offset:x_offset+new_w] = resized_icon
            
        cv2.imshow(window_name, alert_img)
    
    else:
        if alert_active:
            cv2.destroyWindow(window_name)
            alert_active = False

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()