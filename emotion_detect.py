import cv2
import numpy as np

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

def detect_emotion(face_roi, gray_face):
    height, width = face_roi.shape
    
    # Detect features using Haar cascades
    smiles = smile_cascade.detectMultiScale(gray_face, 1.8, 20)
    eyes = eye_cascade.detectMultiScale(gray_face, 1.1, 5)
    
    # Analyze facial regions
    upper_face = face_roi[:height//2, :]
    lower_face = face_roi[height//2:, :]
    
    upper_mean = np.mean(upper_face)
    lower_mean = np.mean(lower_face)
    
    # Real emotion detection based on actual expressions
    if len(smiles) > 0:
        return 'Happy'
    elif len(eyes) < 2:  # Eyes closed or squinting
        return 'Sad'
    elif upper_mean < 70:  # Dark upper face (frowning)
        return 'Angry'
    elif len(eyes) > 2:  # Wide eyes
        return 'Surprise'
    elif lower_mean < upper_mean - 20:  # Dark mouth area
        return 'Fear'
    else:
        return 'Neutral'

def main():
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Camera not found")
        return
    
    print("Express emotions with your face:")
    print("Smile = Happy, Squint = Sad, Frown = Angry")
    print("Wide eyes = Surprise, Tense = Fear, Relax = Neutral")
    print("Press 'q' or ESC to quit")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        
        for (x, y, w, h) in faces:
            if w > 80 and h > 80:
                face_roi = gray[y:y+h, x:x+w]
                face_roi_resized = cv2.resize(face_roi, (150, 150))
                
                emotion = detect_emotion(face_roi_resized, face_roi)
                
                colors = {
                    'Happy': (0, 255, 0),
                    'Sad': (255, 0, 0),
                    'Angry': (0, 0, 255),
                    'Surprise': (0, 255, 255),
                    'Fear': (255, 0, 255),
                    'Neutral': (128, 128, 128)
                }
                
                color = colors.get(emotion, (255, 255, 255))
                
                cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
                cv2.putText(frame, emotion, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
        
        cv2.imshow('Real Emotion Detection', frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q') or key == 27:
            break
    
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()