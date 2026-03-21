import tkinter as tk
from tkinter import ttk, filedialog
from PIL import Image, ImageTk
import threading
import queue
from modules.speech import SpeechRecognizer
from modules.tts import TextToSpeech
from modules.vision import ImageRecognizer
from datetime import datetime

class BlindAssistantUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Blind Assistant")
        
        # Set fixed window size (1200x800)
        self.root.geometry("1200x800")
        self.root.resizable(False, False)
        
        # Initialize colors
        self.colors = {
            'bg': '#000033',  # Dark navy background
            'upload_container': '#4B367C',  # Purple container
            'chat_container': '#1A1A4D',  # Slightly lighter navy for chat
            'button_bg': '#FFFFFF',  # White buttons
            'button_fg': '#000033',  # Dark navy text for buttons
            'text': '#FFFFFF',  # White text
            'message_system': '#FFE6E6',  # Light pink for system
            'message_user': '#E6E6FF'  # Light blue for user
        }
        
        # Initialize components
        self.speech_recognizer = SpeechRecognizer()
        self.tts_engine = TextToSpeech()
        self.vision = ImageRecognizer()
        
        # Window dimensions
        self.WINDOW_WIDTH = 1200
        self.WINDOW_HEIGHT = 800
        self.IMAGE_DISPLAY_SIZE = (400, 400)  # Fixed size for image display
        
        # Configure styles
        self.setup_styles()
        self.setup_ui()
        
        # Initialize message queue and speech recognition thread
        self.message_queue = queue.Queue()
        self.speech_thread = None
        self.is_listening = False
        
        # Start message processing
        self.process_messages()
        
        # Schedule welcome message after UI is loaded
        self.root.after(1000, self.welcome_user)
        
    def setup_styles(self):
        style = ttk.Style()
        style.configure('Main.TFrame', background=self.colors['bg'])
        style.configure('Left.TFrame', background=self.colors['bg'])
        style.configure('Right.TFrame', background=self.colors['bg'])
        style.configure('Upload.TFrame', background=self.colors['upload_container'])
        style.configure('Chat.TFrame', background=self.colors['chat_container'])
        style.configure('Messages.TFrame', background=self.colors['chat_container'])
        style.configure('Controls.TFrame', background=self.colors['bg'])
        style.configure('Buttons.TFrame', background=self.colors['bg'])
        style.configure('Image.TLabel', background=self.colors['upload_container'])
        style.configure('Custom.TButton',
                       background=self.colors['button_bg'],
                       foreground=self.colors['button_fg'],
                       relief='raised',
                       font=('Arial', 12),
                       padding=10)
        style.configure('Status.TLabel',
                       background=self.colors['bg'],
                       foreground=self.colors['text'],
                       font=('Arial', 10))

    def setup_ui(self):
        """Setup the UI components"""
        # Main container
        main_container = ttk.Frame(self.root, style='Main.TFrame')
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Left side - Image upload and display (fixed width)
        left_frame = ttk.Frame(main_container, style='Left.TFrame', width=500)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH)
        left_frame.pack_propagate(False)
        
        # Image upload container with fixed size
        self.upload_container = ttk.Frame(left_frame, style='Upload.TFrame')
        self.upload_container.pack(fill=tk.BOTH, expand=True, padx=(0, 20))
        
        # Center frame for image display
        image_center_frame = ttk.Frame(self.upload_container, style='Upload.TFrame')
        image_center_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # Image display label with fixed size
        self.image_label = ttk.Label(image_center_frame, style='Image.TLabel')
        self.image_label.pack()
        
        # Right side - Chat interface (fixed width)
        right_frame = ttk.Frame(main_container, style='Right.TFrame', width=600)
        right_frame.pack(side=tk.LEFT, fill=tk.BOTH)
        right_frame.pack_propagate(False)
        
        # Chat messages container (70% height)
        messages_container = ttk.Frame(right_frame, style='Messages.TFrame')
        messages_container.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        messages_container.configure(height=int(800 * 0.7))  # 70% of window height
        messages_container.pack_propagate(False)
        
        # Canvas for scrolling
        self.canvas = tk.Canvas(messages_container, bg=self.colors['chat_container'], 
                              highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(messages_container, orient="vertical", 
                                     command=self.canvas.yview)
        
        # Messages frame
        self.messages_frame = ttk.Frame(self.canvas, style='Messages.TFrame')
        
        # Configure canvas scrolling
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 2))
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Create window in canvas for messages
        self.canvas_frame = self.canvas.create_window(
            (0, 0), 
            window=self.messages_frame, 
            anchor="nw",
            width=self.canvas.winfo_width()
        )
        
        # Configure scrolling events
        self.messages_frame.bind("<Configure>", self.on_frame_configure)
        self.canvas.bind('<Configure>', self.on_canvas_configure)
        self.messages_frame.bind("<Enter>", lambda e: self.bind_mouse_scroll())
        self.messages_frame.bind("<Leave>", lambda e: self.unbind_mouse_scroll())
        
        # Bottom controls container
        controls_container = ttk.Frame(right_frame, style='Controls.TFrame')
        controls_container.pack(fill=tk.X, pady=(0, 10))
        
        # Status label (bottom left)
        self.status_label = ttk.Label(controls_container, 
                                    text="READY TO ASSIST",
                                    style='Status.TLabel')
        self.status_label.pack(side=tk.LEFT)
        
        # Buttons frame (bottom right, vertical stack)
        buttons_frame = ttk.Frame(controls_container, style='Buttons.TFrame')
        buttons_frame.pack(side=tk.RIGHT)
        
        # Upload button
        upload_btn = ttk.Button(buttons_frame, 
                              text="Upload Image",
                              style='Custom.TButton',
                              command=self.upload_image)
        upload_btn.pack(side=tk.TOP, pady=(0, 10))
        
        # Microphone button
        self.mic_btn = ttk.Button(buttons_frame, 
                                text="Ask Question",
                                style='Custom.TButton',
                                command=self.toggle_listening)
        self.mic_btn.pack(side=tk.TOP, pady=(0, 10))
        
        # Reset button
        reset_btn = ttk.Button(buttons_frame,
                             text="Reset Session",
                             style='Custom.TButton',
                             command=self.reset_session)
        reset_btn.pack(side=tk.TOP)
        
        # Add initial system message
        self.add_message("Hello! I'm ready to assist you.", is_user=False)

    def bind_mouse_scroll(self):
        """Bind mouse wheel scrolling"""
        self.canvas.bind_all("<MouseWheel>", self.on_mousewheel)
        
    def unbind_mouse_scroll(self):
        """Unbind mouse wheel scrolling"""
        self.canvas.unbind_all("<MouseWheel>")

    def on_frame_configure(self, event=None):
        """Reset the scroll region to encompass the inner frame"""
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        if event is None:  # Only auto-scroll on new messages
            self.canvas.yview_moveto(1.0)
        
    def on_canvas_configure(self, event):
        """When canvas is resized, resize the inner frame to match"""
        width = event.width - 4  # Account for canvas borders
        self.canvas.itemconfig(self.canvas_frame, width=width)
        
    def on_mousewheel(self, event):
        """Handle mouse wheel scrolling"""
        if self.canvas.winfo_height() < self.messages_frame.winfo_height():
            self.canvas.yview_scroll(-1 * (event.delta // 120), "units")

    def toggle_listening(self):
        """Toggle speech recognition on/off"""
        if not self.is_listening:
            # Start listening
            self.is_listening = True
            self.mic_btn.configure(text="")  # Change to stop symbol
            self.status_label.configure(text="Listening...")
            
            # Initialize speech recognizer and start microphone
            self.speech_recognizer.start_microphone()
            
            # Start speech recognition in a separate thread
            self.speech_thread = threading.Thread(target=self.listen_for_speech)
            self.speech_thread.daemon = True
            self.speech_thread.start()
        else:
            # Stop listening
            self.stop_listening()

    def stop_listening(self):
        """Stop speech recognition"""
        if not self.is_listening:  # Already stopped
            return
            
        self.is_listening = False
        self.mic_btn.configure(text="")
        self.status_label.configure(text="READY TO ASSIST")
        
    def listen_for_speech(self):
        """Background thread for speech recognition"""
        try:
            current_partial = ""
            while self.is_listening:
                text = self.speech_recognizer.listen()
                if text:  # Got partial result
                    # Update status with current partial text
                    if text != current_partial:
                        current_partial = text
                        self.root.after(0, lambda t=text: self.status_label.configure(
                            text=f"Listening: {t}..."
                        ))
            
            # Get the complete text when stopped
            final_text = self.speech_recognizer.stop_microphone()
            if final_text and final_text.strip():
                # Process in the main thread
                self.root.after(0, lambda: self.process_final_text(final_text))
                    
        except Exception as e:
            print(f"Error in speech recognition: {e}")
            self.root.after(0, lambda: self.message_queue.put(("system", "Sorry, I encountered an error while listening.")))
        finally:
            # Ensure we reset the UI state in the main thread
            self.root.after(0, self.stop_listening)
            
    def process_final_text(self, final_text):
        """Process the final text in the main thread"""
        try:
            # Add user message to chat
            self.add_message(final_text, is_user=True)
            
            # Process the speech based on context
            if self.vision.current_image:
                # If we have an image, treat it as a question about the image
                response = self.vision.answer_question(final_text)
            else:
                # No image context, just echo for now
                response = f"Please upload an image to ask questions about it."
            
            # First display the response
            self.add_message(response, is_user=False)
            self.root.update()  # Force update to show text immediately
            
            # Then speak the response
            self.root.after(100, lambda: self.tts_engine.speak(response))
            
        except Exception as e:
            print(f"Error processing final text: {e}")
            self.add_message("Sorry, I encountered an error processing your speech.", is_user=False)

    def process_messages(self):
        """Process messages from the queue and update UI"""
        try:
            while True:
                msg_type, message = self.message_queue.get_nowait()
                self.add_message(message, is_user=(msg_type == "user"))
                self.message_queue.task_done()
        except queue.Empty:
            pass
        finally:
            # Schedule next check
            self.root.after(100, self.process_messages)

    def add_message(self, text, is_user=True):
        """Add a message to the chat interface"""
        frame = ttk.Frame(self.messages_frame, style='Messages.TFrame')
        frame.pack(fill=tk.X, pady=10)
        
        # Create message bubble with timestamp
        bubble = ttk.Frame(frame, style='Messages.TFrame')
        
        # Add timestamp
        timestamp = datetime.now().strftime("%H:%M:%S")
        time_label = ttk.Label(bubble,
                             text=timestamp,
                             foreground='#888888',
                             background=self.colors['message_user' if is_user else 'message_system'])
        time_label.pack(anchor=tk.E if is_user else tk.W, padx=5)
        
        # Add message text
        msg_label = ttk.Label(bubble,
                            text=text,
                            wraplength=400,
                            justify=tk.RIGHT if is_user else tk.LEFT,
                            foreground='#000000',
                            background=self.colors['message_user' if is_user else 'message_system'])
        msg_label.pack(padx=10, pady=5)
        
        bubble.pack(side=tk.RIGHT if is_user else tk.LEFT, padx=20)
        
        # Update scroll region and auto-scroll to bottom
        self.messages_frame.update_idletasks()
        self.on_frame_configure()

    def upload_image(self):
        """Handle image upload and analysis"""
        file_path = filedialog.askopenfilename(
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.gif *.bmp"),
                ("All files", "*.*")
            ]
        )
        if file_path:
            # First update status
            self.status_label.configure(text="Loading image...")
            self.root.update()  # Force update the UI
            
            try:
                # Load and resize image to fixed display size
                image = Image.open(file_path)
                # Resize image maintaining aspect ratio
                img_ratio = image.size[0] / image.size[1]
                if img_ratio > 1:
                    new_width = self.IMAGE_DISPLAY_SIZE[0]
                    new_height = int(new_width / img_ratio)
                else:
                    new_height = self.IMAGE_DISPLAY_SIZE[1]
                    new_width = int(new_height * img_ratio)
                
                image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(image)
                
                # Update image display
                self.image_label.configure(image=photo)
                self.image_label.image = photo  # Keep reference
                
                # Update status for processing
                self.status_label.configure(text="Processing image...")
                self.add_message("Analyzing image...", is_user=False)
                self.root.update()  # Force update the UI
                
                # Now process the image in the background
                self.root.after(100, lambda: self.process_image(file_path))
                
            except Exception as e:
                error_msg = f"Error loading image: {str(e)}"
                print(error_msg)
                self.add_message(error_msg, is_user=False)
                self.status_label.configure(text="Error loading image")

    def process_image(self, image_path):
        """Process uploaded image with vision model"""
        try:
            # Get image description using the new vision module
            description = self.vision.describe_image(image_path)
            
            # First update status and add description to chat
            self.status_label.configure(text="READY TO ASSIST")
            self.add_message(description, is_user=False)
            self.root.update()  # Force update to show text immediately
            
            # Then speak the description
            self.root.after(100, lambda: self.tts_engine.speak(description))
            
        except Exception as e:
            error_msg = f"Error processing image: {e}"
            print(error_msg)
            self.add_message(error_msg, is_user=False)
            self.status_label.configure(text="Error processing image")

    def reset_session(self):
        """Reset the application state"""
        # Stop any ongoing speech recognition
        if self.is_listening:
            self.stop_listening()
        
        # Clear the chat interface
        for widget in self.messages_frame.winfo_children():
            widget.destroy()
        
        # Clear the image if any
        self.image_label.configure(image='')
        self.vision.current_image = None  # Reset vision module state
        
        # Add initial system message
        self.add_message("Hello! I'm ready to assist you.", is_user=False)

    def ask_question(self):
        # Add a placeholder for asking a question
        pass

    def save_image(self):
        # Add a placeholder for saving the image
        pass

    def welcome_user(self):
        """Play welcome message when application starts"""
        try:
            welcome_message = "Welcome to Blind Assistant! I'm ready to help you. You can upload an image, ask questions, or use voice commands."
            self.add_message(welcome_message, is_user=False)
            # Run TTS in a separate thread to prevent UI freezing
            threading.Thread(target=self.tts_engine.speak, args=(welcome_message,), daemon=True).start()
        except Exception as e:
            print(f"Error in welcome message: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = BlindAssistantUI(root)
    root.mainloop()
