import ollama
from PIL import Image
import base64

class ImageRecognizer:
    def __init__(self):
        self.current_image = None
        self.model = "llava:7b"

    def encode_image(self, image_path):
        """Convert image to base64"""
        try:
            with open(image_path, "rb") as img:
                return base64.b64encode(img.read()).decode("utf-8")
        except Exception as e:
            print("Error encoding image:", e)
            return None

    def load_image(self, image_path):
        """Load image"""
        try:
            image = Image.open(image_path)
            return image
        except Exception as e:
            print("Error loading image:", e)
            return None

    def describe_image(self, image_path):
        """Generate description of the image"""
        try:
            encoded_image = self.encode_image(image_path)

            if not encoded_image:
                return "Could not read the image."

            response = ollama.chat(
                model=self.model,
                messages=[{
                    "role": "user",
                    "content": (
                        "Describe this image in one short simple sentence "
                        "using clear everyday English."
                    ),
                    "images": [encoded_image]
                }]
            )

            self.current_image = encoded_image
            return response["message"]["content"]

        except Exception as e:
            print("Error analyzing image:", e)
            return "Sorry, I encountered an error while analyzing the image."

    def answer_question(self, question):
        """Answer question about the current image"""
        if not self.current_image:
            return "Please provide an image first before asking questions."

        try:
            response = ollama.chat(
                model=self.model,
                messages=[{
                    "role": "user",
                    "content": f"Answer this question about the image in one clear sentence: {question}",
                    "images": [self.current_image]
                }]
            )

            return response["message"]["content"]

        except Exception as e:
            print("Error processing question:", e)
            return "Sorry, I encountered an error while processing your question."