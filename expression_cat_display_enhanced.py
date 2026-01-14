"""
Enhanced Facial Expression Cat Display with Real Cat Images
"""

import cv2
import numpy as np
from fer import FER
import os
from datetime import datetime

class EnhancedExpressionCatDisplay:
    def __init__(self, cat_images_folder='cat_images'):
        # Initialize the facial expression detector
        print("Initializing facial expression detector...")
        self.detector = FER(mtcnn=True)
        
        # Initialize webcam
        print("Connecting to webcam...")
        self.cap = cv2.VideoCapture(0)
        
        if not self.cap.isOpened():
            raise Exception("Could not open webcam")
        
        # Set webcam resolution
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        
        # Expression to cat image mapping
        self.cat_images = {}
        self.current_cat = None
        self.current_expression = "neutral"
        self.cat_images_folder = cat_images_folder
        
        # Load cat images
        self.load_cat_images()
        
        # For smoothing expression detection
        self.expression_buffer = []
        self.buffer_size = 5
        
        print("Initialization complete!\n")
        
    def load_cat_images(self):
        """Load cat images from folder or create placeholders"""
        expressions = ['happy', 'sad', 'angry', 'surprise', 'fear', 'disgust', 'neutral']
        
        # Check if cat images folder exists
        if os.path.exists(self.cat_images_folder):
            print(f"Loading cat images from '{self.cat_images_folder}' folder...")
            for expr in expressions:
                # Try different image formats
                for ext in ['.jpg', '.jpeg', '.png', '.gif']:
                    img_path = os.path.join(self.cat_images_folder, f'{expr}{ext}')
                    if os.path.exists(img_path):
                        img = cv2.imread(img_path)
                        if img is not None:
                            self.cat_images[expr] = img
                            print(f"  ✓ Loaded {expr}{ext}")
                            break
                
                # If no image found, create placeholder
                if expr not in self.cat_images:
                    print(f"  ✗ No image found for {expr}, creating placeholder")
                    self.cat_images[expr] = self.create_placeholder(expr)
        else:
            print(f"Cat images folder '{self.cat_images_folder}' not found.")
            print("Creating placeholder images with colors...\n")
            for expr in expressions:
                self.cat_images[expr] = self.create_placeholder(expr)
        
        self.current_cat = self.cat_images['neutral']
    
    def create_placeholder(self, expression):
        """Create a colorful placeholder image"""
        colors = {
            'happy': (100, 255, 100),
            'sad': (255, 100, 100),
            'angry': (50, 50, 255),
            'surprise': (100, 255, 255),
            'fear': (200, 100, 255),
            'disgust': (100, 200, 150),
            'neutral': (200, 200, 200)
        }
        
        emojis = {
            'happy': '😸',
            'sad': '😿',
            'angry': '😾',
            'surprise': '🙀',
            'fear': '😹',
            'disgust': '😼',
            'neutral': '😺'
        }
        
        img = np.zeros((500, 500, 3), dtype=np.uint8)
        color = colors[expression]
        
        # Create gradient background
        for i in range(500):
            brightness = 1 - (i / 500) * 0.3
            img[i, :] = [int(c * brightness) for c in color]
        
        # Add decorative circle
        cv2.circle(img, (250, 250), 150, (255, 255, 255), 3)
        
        # Add text background
        cv2.rectangle(img, (50, 180), (450, 320), (255, 255, 255), -1)
        cv2.rectangle(img, (50, 180), (450, 320), (0, 0, 0), 3)
        
        # Add emoji and text
        emoji = emojis.get(expression, '🐱')
        text1 = emoji + " " + expression.upper()
        text2 = "CAT"
        
        font = cv2.FONT_HERSHEY_SIMPLEX
        
        # Calculate text positions
        text1_size = cv2.getTextSize(text1, font, 1.2, 3)[0]
        text1_x = (500 - text1_size[0]) // 2
        
        text2_size = cv2.getTextSize(text2, font, 1.5, 3)[0]
        text2_x = (500 - text2_size[0]) // 2
        
        # Draw text
        cv2.putText(img, text1, (text1_x, 230), font, 1.2, (0, 0, 0), 3)
        cv2.putText(img, text2, (text2_x, 280), font, 1.5, (0, 0, 0), 3)
        
        return img
    
    def get_dominant_expression(self, emotions):
        """Get the dominant expression from detected emotions"""
        if not emotions:
            return 'neutral'
        
        max_emotion = max(emotions.items(), key=lambda x: x[1])
        return max_emotion[0]
    
    def smooth_expression(self, expression):
        """Smooth expression detection using a buffer"""
        self.expression_buffer.append(expression)
        
        if len(self.expression_buffer) > self.buffer_size:
            self.expression_buffer.pop(0)
        
        if self.expression_buffer:
            return max(set(self.expression_buffer), key=self.expression_buffer.count)
        return expression
    
    def run(self):
        """Main loop"""
        print("=" * 70)
        print(" " * 20 + "FACIAL EXPRESSION CAT DISPLAY")
        print("=" * 70)
        print("\n📸 Instructions:")
        print("  • Make different facial expressions to see different cats!")
        print("  • Press 'q' to quit")
        print("  • Press 's' to save a screenshot")
        print("  • Press 'r' to reset expression detection")
        print("\n🎭 Supported Expressions:")
        print("  Happy | Sad | Angry | Surprise | Fear | Disgust | Neutral")
        print("\n" + "=" * 70)
        print("\nStarting webcam feed...\n")
        
        frame_count = 0
        last_detection_time = 0
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                print("Failed to grab frame")
                break
            
            frame = cv2.flip(frame, 1)
            
            # Detect expressions every 3 frames
            if frame_count % 3 == 0:
                try:
                    result = self.detector.detect_emotions(frame)
                    
                    if result:
                        emotions = result[0]['emotions']
                        expression = self.get_dominant_expression(emotions)
                        expression = self.smooth_expression(expression)
                        
                        if expression != self.current_expression:
                            self.current_expression = expression
                            self.current_cat = self.cat_images[expression]
                            print(f"🎭 Expression: {expression.upper()}")
                        
                        # Draw face box and emotions
                        box = result[0]['box']
                        x, y, w, h = box
                        
                        # Draw rounded rectangle
                        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 3)
                        
                        # Display top 3 emotions
                        y_offset = y - 15
                        for emotion, confidence in sorted(emotions.items(), 
                                                         key=lambda x: x[1], 
                                                         reverse=True)[:3]:
                            bar_width = int(confidence * 100)
                            text = f"{emotion}: {confidence:.0%}"
                            
                            # Background for text
                            text_size = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)[0]
                            cv2.rectangle(frame, (x, y_offset - 20), 
                                        (x + text_size[0] + 10, y_offset), 
                                        (0, 0, 0), -1)
                            
                            cv2.putText(frame, text, (x + 5, y_offset - 5), 
                                      cv2.FONT_HERSHEY_SIMPLEX, 0.6, 
                                      (0, 255, 0), 2)
                            y_offset -= 25
                
                except Exception as e:
                    print(f"⚠ Detection error: {e}")
            
            frame_count += 1
            
            # Resize for display
            display_frame = cv2.resize(frame, (640, 480))
            display_cat = cv2.resize(self.current_cat, (640, 480))
            
            # Create combined display
            combined = np.hstack([display_frame, display_cat])
            
            # Add title bar
            title_bar = np.zeros((60, 1280, 3), dtype=np.uint8)
            title_bar[:] = (50, 50, 50)
            
            cv2.putText(title_bar, "YOUR FACE", (220, 40), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)
            cv2.putText(title_bar, "CAT MOOD", (860, 40), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)
            
            # Add current expression indicator
            expr_text = f"Current: {self.current_expression.upper()}"
            cv2.putText(title_bar, expr_text, (500, 40), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (100, 255, 100), 2)
            
            # Combine with title bar
            final_display = np.vstack([title_bar, combined])
            
            cv2.imshow('Expression Cat Display', final_display)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                print("\n👋 Exiting...")
                break
            elif key == ord('s'):
                filename = f"expression_cat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
                cv2.imwrite(filename, final_display)
                print(f"📸 Screenshot saved: {filename}")
            elif key == ord('r'):
                self.expression_buffer = []
                print("🔄 Expression detection reset")
        
        self.cap.release()
        cv2.destroyAllWindows()
        print("\n✅ Program closed successfully!\n")

def main():
    print("\n" + "=" * 70)
    print(" " * 15 + "🐱 FACIAL EXPRESSION CAT DISPLAY 🐱")
    print("=" * 70 + "\n")
    
    try:
        app = EnhancedExpressionCatDisplay()
        app.run()
    except KeyboardInterrupt:
        print("\n\n⚠ Program interrupted by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 Troubleshooting tips:")
        print("  1. Make sure you have a working webcam")
        print("  2. Check that all packages are installed: pip install -r requirements.txt")
        print("  3. Verify webcam permissions in your OS settings")
        print("  4. Close other programs using the webcam")

if __name__ == "__main__":
    main()
