"""
Facial Expression Cat Display
Detects your facial expression and displays a corresponding cat image
"""

import cv2
import numpy as np
from fer import FER
import os
from datetime import datetime

class ExpressionCatDisplay:
    def __init__(self):
        # Initialize the facial expression detector
        self.detector = FER(mtcnn=True)
        
        # Initialize webcam
        self.cap = cv2.VideoCapture(0)
        
        # Set webcam resolution
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        
        # Expression to cat image mapping
        self.cat_images = {}
        self.current_cat = None
        self.current_expression = "neutral"
        
        # Load cat images
        self.load_cat_images()
        
        # For smoothing expression detection
        self.expression_buffer = []
        self.buffer_size = 5
        
    def load_cat_images(self):
        """Load cat images for different expressions"""
        # We'll create placeholder images with text
        # In a real project, you'd load actual cat images
        expressions = ['happy', 'sad', 'angry', 'surprise', 'fear', 'disgust', 'neutral']
        colors = {
            'happy': (0, 255, 0),      # Green
            'sad': (255, 0, 0),        # Blue
            'angry': (0, 0, 255),      # Red
            'surprise': (0, 255, 255), # Yellow
            'fear': (255, 0, 255),     # Magenta
            'disgust': (128, 128, 0),  # Teal
            'neutral': (200, 200, 200) # Gray
        }
        
        for expr in expressions:
            # Create a colored image with text
            img = np.zeros((400, 400, 3), dtype=np.uint8)
            color = colors[expr]
            img[:] = color
            
            # Add text
            cat_emojis = {
                'happy': '😸 Happy Cat',
                'sad': '😿 Sad Cat',
                'angry': '😾 Angry Cat',
                'surprise': '🙀 Surprised Cat',
                'fear': '😹 Scared Cat',
                'disgust': '😼 Disgusted Cat',
                'neutral': '😺 Calm Cat'
            }
            
            text = cat_emojis.get(expr, f'{expr.upper()} Cat')
            
            # Add white background for text
            cv2.rectangle(img, (50, 150), (350, 250), (255, 255, 255), -1)
            
            # Add text
            font = cv2.FONT_HERSHEY_SIMPLEX
            text_size = cv2.getTextSize(text, font, 0.8, 2)[0]
            text_x = (400 - text_size[0]) // 2
            cv2.putText(img, text, (text_x, 210), font, 0.8, (0, 0, 0), 2)
            
            self.cat_images[expr] = img
        
        self.current_cat = self.cat_images['neutral']
    
    def get_dominant_expression(self, emotions):
        """Get the dominant expression from detected emotions"""
        if not emotions:
            return 'neutral'
        
        # Get the emotion with highest confidence
        max_emotion = max(emotions.items(), key=lambda x: x[1])
        return max_emotion[0]
    
    def smooth_expression(self, expression):
        """Smooth expression detection using a buffer"""
        self.expression_buffer.append(expression)
        
        if len(self.expression_buffer) > self.buffer_size:
            self.expression_buffer.pop(0)
        
        # Return most common expression in buffer
        if self.expression_buffer:
            return max(set(self.expression_buffer), key=self.expression_buffer.count)
        return expression
    
    def run(self):
        """Main loop for the application"""
        print("=" * 60)
        print("Facial Expression Cat Display")
        print("=" * 60)
        print("\nInstructions:")
        print("- Make different facial expressions to see different cats!")
        print("- Press 'q' to quit")
        print("- Press 's' to save current frame")
        print("\nStarting webcam...\n")
        
        frame_count = 0
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                print("Failed to grab frame")
                break
            
            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Detect expressions every 3 frames for performance
            if frame_count % 3 == 0:
                try:
                    # Detect emotions
                    result = self.detector.detect_emotions(frame)
                    
                    if result:
                        # Get the first face detected
                        emotions = result[0]['emotions']
                        expression = self.get_dominant_expression(emotions)
                        
                        # Smooth the expression
                        expression = self.smooth_expression(expression)
                        
                        # Update cat image if expression changed
                        if expression != self.current_expression:
                            self.current_expression = expression
                            self.current_cat = self.cat_images[expression]
                            print(f"Expression detected: {expression.upper()}")
                        
                        # Draw face box
                        box = result[0]['box']
                        x, y, w, h = box
                        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                        
                        # Display emotion confidence
                        y_offset = y - 10
                        for emotion, confidence in sorted(emotions.items(), 
                                                         key=lambda x: x[1], 
                                                         reverse=True)[:3]:
                            text = f"{emotion}: {confidence:.2f}"
                            cv2.putText(frame, text, (x, y_offset), 
                                      cv2.FONT_HERSHEY_SIMPLEX, 0.5, 
                                      (0, 255, 0), 1)
                            y_offset -= 20
                
                except Exception as e:
                    print(f"Detection error: {e}")
            
            frame_count += 1
            
            # Resize frames for display
            display_frame = cv2.resize(frame, (640, 480))
            display_cat = cv2.resize(self.current_cat, (640, 480))
            
            # Combine frames side by side
            combined = np.hstack([display_frame, display_cat])
            
            # Add title
            cv2.putText(combined, "Your Face", (200, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            cv2.putText(combined, "Cat Mood", (840, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            
            # Display the combined frame
            cv2.imshow('Expression Cat Display', combined)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                print("\nExiting...")
                break
            elif key == ord('s'):
                # Save screenshot
                filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
                cv2.imwrite(filename, combined)
                print(f"Screenshot saved: {filename}")
        
        # Cleanup
        self.cap.release()
        cv2.destroyAllWindows()
        print("Program closed successfully!")

def main():
    try:
        app = ExpressionCatDisplay()
        app.run()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user")
    except Exception as e:
        print(f"\nError: {e}")
        print("\nMake sure you have:")
        print("1. A working webcam")
        print("2. All required packages installed")
        print("3. Proper permissions to access the webcam")

if __name__ == "__main__":
    main()
