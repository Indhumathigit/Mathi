import pyttsx3

class TextToSpeech:
    def __init__(self):
        self.engine = pyttsx3.init()
        # Set properties
        self.engine.setProperty('rate', 150)    # Speaking rate
        self.engine.setProperty('volume', 0.9)  # Volume (0-1)
        
        # Get available voices and set to a female voice if available
        voices = self.engine.getProperty('voices')
        for voice in voices:
            if "female" in voice.name.lower():
                self.engine.setProperty('voice', voice.id)
                break

    def speak(self, text):
        """Convert text to speech and play it"""
        self.engine.say(text)
        self.engine.runAndWait()

    def adjust_rate(self, rate):
        """Adjust speaking rate (words per minute)"""
        self.engine.setProperty('rate', rate)

    def adjust_volume(self, volume):
        """Adjust volume (0-1)"""
        self.engine.setProperty('volume', volume)
