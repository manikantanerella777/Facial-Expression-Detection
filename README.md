# Facial Expression Detection

A real-time facial expression detection system using OpenCV and Python that can recognize 6 different emotions: Happy, Sad, Angry, Surprise, Fear, and Neutral.

## Features

- Real-time emotion detection using webcam
- Detects 6 emotions: Happy, Sad, Angry, Surprise, Fear, Neutral
- Uses Haar Cascade classifiers for face, smile, and eye detection
- Color-coded emotion display
- Simple and lightweight implementation

## Requirements

- Python 3.7+
- OpenCV
- NumPy

## Installation

1. Clone the repository:
```bash
git clone https://github.com/manikantanerella777/Facial-Expression-Detection.git
cd Facial-Expression-Detection
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

## Usage

Run the emotion detection:
```bash
python emotion_detect.py
```

### How to Express Emotions:
- **Happy**: Smile
- **Sad**: Close or squint your eyes
- **Angry**: Frown deeply
- **Surprise**: Open eyes very wide
- **Fear**: Make tense face
- **Neutral**: Relax your face

Press 'q' or ESC to quit the application.

## How It Works

The system uses OpenCV's Haar Cascade classifiers to detect:
1. Face detection
2. Smile detection for happiness
3. Eye detection for various emotions
4. Facial region analysis for other emotions

## Project Structure

```
facial_emotions/
├── emotion_detect.py    # Main emotion detection script
├── requirements.txt     # Python dependencies
└── README.md           # Project documentation
```

## Contributing

Feel free to fork this project and submit pull requests for improvements.

## License

This project is open source and available under the MIT License.