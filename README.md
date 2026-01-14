# Facial Expression Cat Display 🐱😊

A fun computer vision project that detects your facial expressions in real-time and displays a corresponding cat image!

## Features
- Real-time facial expression detection
- Displays different cat moods based on your expression
- Supports 7 emotions: happy, sad, angry, surprise, fear, disgust, neutral
- Smooth expression transitions
- Screenshot capability
- Mirror mode for natural interaction

## Prerequisites
- Python 3.8 or higher
- Webcam
- Windows, macOS, or Linux

## Installation Steps

### Step 1: Install Python
Make sure you have Python 3.8+ installed. Check by running:
```bash
python --version
```
or
```bash
python3 --version
```

### Step 2: Create a Virtual Environment (Recommended)
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Required Packages
```bash
pip install -r requirements.txt
```

This will install:
- `opencv-python`: For webcam access and image processing
- `fer`: Facial Expression Recognition library
- `tensorflow`: Deep learning backend for FER
- `mtcnn`: Face detection model
- `numpy`: Numerical operations

**Note:** Installation may take 5-10 minutes as TensorFlow is a large package.

### Step 4: Run the Program
```bash
python expression_cat_display.py
```

## How to Use

1. **Start the program** - Your webcam will activate
2. **Position your face** - Make sure your face is visible in the webcam
3. **Make expressions** - Try different facial expressions:
   - 😊 Smile → Happy Cat
   - 😢 Sad face → Sad Cat
   - 😠 Angry face → Angry Cat
   - 😲 Surprised face → Surprised Cat
   - 😨 Fearful face → Scared Cat
   - 🤢 Disgusted face → Disgusted Cat
   - 😐 Neutral face → Calm Cat

4. **Controls:**
   - Press `q` to quit
   - Press `s` to save a screenshot

## Troubleshooting

### Webcam not working
- **Check permissions**: Make sure your OS allows webcam access
- **Try different camera index**: Change `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)` in the code
- **Close other programs**: Make sure no other program is using the webcam

### Installation errors
- **TensorFlow issues**: 
  ```bash
  pip install tensorflow==2.15.0 --upgrade
  ```
- **OpenCV issues**:
  ```bash
  pip install opencv-python --upgrade
  ```
- **On macOS with M1/M2**: Use miniforge and install with conda:
  ```bash
  conda install -c apple tensorflow-deps
  pip install tensorflow-macos
  ```

### Expression detection not working
- Ensure good lighting
- Face the camera directly
- Make exaggerated expressions initially
- Wait a few seconds for the model to load

### Performance issues
- The program detects expressions every 3 frames for performance
- Reduce webcam resolution in the code if needed
- Close other resource-intensive programs

## Customization

### Adding Real Cat Images
Replace the placeholder images with actual cat photos:

1. Create a folder called `cat_images`
2. Add images named: `happy.jpg`, `sad.jpg`, `angry.jpg`, `surprise.jpg`, `fear.jpg`, `disgust.jpg`, `neutral.jpg`
3. Modify the `load_cat_images()` function:

```python
def load_cat_images(self):
    expressions = ['happy', 'sad', 'angry', 'surprise', 'fear', 'disgust', 'neutral']
    for expr in expressions:
        img_path = f'cat_images/{expr}.jpg'
        if os.path.exists(img_path):
            self.cat_images[expr] = cv2.imread(img_path)
```

### Adjusting Sensitivity
Change the `buffer_size` in `__init__` to make expression detection more or less sensitive:
- Smaller value (3-5): More responsive, but may flicker
- Larger value (7-10): Smoother, but slower to respond

### Changing Window Size
Modify the resize dimensions in the `run()` method:
```python
display_frame = cv2.resize(frame, (800, 600))  # Change these values
display_cat = cv2.resize(self.current_cat, (800, 600))
```

## Project Structure
```
expression_cat_display/
│
├── expression_cat_display.py  # Main program
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## How It Works

1. **Face Detection**: Uses MTCNN (Multi-task Cascaded Convolutional Networks) to detect faces
2. **Expression Recognition**: FER (Facial Expression Recognition) analyzes facial landmarks
3. **Emotion Classification**: Deep learning model classifies expressions into 7 categories
4. **Smoothing**: Uses a buffer to prevent rapid flickering between expressions
5. **Display**: Shows your webcam feed and corresponding cat image side by side

## Future Enhancements
- Add sound effects for each emotion
- Create animated cat GIFs instead of static images
- Add multiple cat breeds
- Save expression history
- Add filters and effects
- Mobile app version

## Credits
- FER library: https://github.com/justinshenk/fer
- OpenCV: https://opencv.org/
- MTCNN: https://github.com/ipazc/mtcnn

## License
MIT License - Feel free to modify and use for your own projects!

## Support
If you encounter issues:
1. Check the Troubleshooting section above
2. Ensure all packages are installed correctly
3. Verify webcam is working with other applications
4. Check Python version compatibility

Happy coding! 🐱✨
