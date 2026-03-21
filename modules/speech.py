from vosk import Model, KaldiRecognizer
import pyaudio
import json

class SpeechRecognizer:
    def __init__(self, model_path='vosk-model-small-en-us-0.15'):
        self.model = Model(model_path)
        self.recognizer = KaldiRecognizer(self.model, 16000)
        self.mic = None
        self.stream = None
        self.accumulated_text = []

    def start_microphone(self):
        self.mic = pyaudio.PyAudio()
        self.stream = self.mic.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=16000,
            input=True,
            frames_per_buffer=8192
        )
        self.stream.start_stream()
        self.accumulated_text = []  # Reset accumulated text
        self.recognizer.Reset()  # Reset the recognizer state

    def stop_microphone(self):
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
        if self.mic:
            self.mic.terminate()
        
        # Return the complete accumulated text
        complete_text = " ".join(self.accumulated_text)
        self.accumulated_text = []  # Reset for next use
        return complete_text

    def listen(self):
        """Listen and accumulate text until stopped"""
        if not self.stream:
            return ""
        
        try:
            data = self.stream.read(4096, exception_on_overflow=False)
            if self.recognizer.AcceptWaveform(data):
                result = json.loads(self.recognizer.Result())
                if result.get('text', '').strip():
                    self.accumulated_text.append(result['text'])
            else:
                # Also check partial results
                partial = json.loads(self.recognizer.PartialResult())
                if partial.get('partial', '').strip():
                    return partial['partial']  # Return partial results for feedback
            
            return ""  # Return empty string if no new text
            
        except Exception as e:
            print(f"Error in listen: {e}")
            return ""
        
    def __del__(self):
        self.stop_microphone()
