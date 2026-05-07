# ============================================================================
# JARVIS AI ASSISTANT - GUI Module
# ============================================================================
# This module handles all GUI-related functionality for the Jarvis chatbot.

import time
import threading
import math
from tkinter import *
from tkinter import font as tkFont
from tkinter import scrolledtext
from PIL import Image, ImageTk, ImageDraw

# ============================================================================
# COLOR & DESIGN CONSTANTS
# ============================================================================

COLOR_PRIMARY = '#1e1e2e'      # Dark background
COLOR_SECONDARY = '#2d2d3d'    # Slightly lighter
COLOR_DARK = '#0d0d1d'         # Very dark
COLOR_GREEN = '#00ff00'        # Bot/Success
COLOR_CYAN = '#00ccff'         # User input
COLOR_YELLOW = '#ffff00'       # Status
COLOR_GRAY = '#888888'         # Placeholder

# Font Sizes
FONT_TITLE = ("Arial", 20, "bold")
FONT_LABEL = ("Arial", 12, "bold")
FONT_INPUT = ("Arial", 11)
FONT_STATUS = ("Arial", 10)
FONT_CHAT = ("Courier", 9)

# Window Configuration
WINDOW_TITLE = "Jarvis AI Assistant"
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 700


# ============================================================================
# GLOBAL GUI COMPONENTS
# ============================================================================

root = None
chat_display = None
masukan = None
status_label = None
animation_label = None
animation_running = False
sound_wave_frames = []
current_frame = 0


# ============================================================================
# CHAT DISPLAY FUNCTIONS
# ============================================================================

def display_message(sender, message):
    """
    Display a message in the chat window with formatting.

    Args:
        sender (str): "Jarvis" or "You"
        message (str): Message text to display
    """
    chat_display.config(state=NORMAL)

    if sender == "Jarvis":
        chat_display.insert(END, f"\n🤖 Jarvis: {message}\n")
        chat_display.tag_add("jarvis", f"end-{len(message)+10}c", "end-1c")
        chat_display.tag_config("jarvis", foreground=COLOR_GREEN, font=("Arial", 10))
    else:
        chat_display.insert(END, f"\n👤 You: {message}\n")
        chat_display.tag_add("user", f"end-{len(message)+6}c", "end-1c")
        chat_display.tag_config("user", foreground=COLOR_CYAN, font=("Arial", 10))

    chat_display.see(END)
    chat_display.config(state=DISABLED)


def update_status(status_text):
    """
    Update the status label with new text.

    Args:
        status_text (str): New status message
    """
    status_label.config(text=status_text)


# ============================================================================
# SOUND WAVE ANIMATION FUNCTIONS
# ============================================================================

def load_sound_wave_assets():
    """Load sound wave animation frames from files."""
    global sound_wave_frames
    
    try:
        for i in range(5):
            try:
                img = Image.open(f'sound_wave_frame_{i}.png')
                photo = ImageTk.PhotoImage(img)
                sound_wave_frames.append(photo)
            except:
                # If individual frames don't exist, create them dynamically
                pass
        
        if not sound_wave_frames:
            # Create frames dynamically if files don't exist
            create_sound_wave_frames_dynamic()
    except Exception as e:
        print(f"Could not load sound wave frames: {e}")


def create_sound_wave_frames_dynamic():
    """Create sound wave frames dynamically in memory with realistic wave effect."""
    global sound_wave_frames
    
    for frame_num in range(8):
        width, height = 150, 100
        img = Image.new('RGBA', (width, height), color=(30, 30, 46, 255))
        draw = ImageDraw.Draw(img)
        
        # Draw smooth ocean-like waves
        # Main wave
        points = []
        offset = frame_num * 15
        for x in range(width):
            y = height // 2 + int(20 * math.sin((x + offset) * 0.08))
            points.append((x, y))
        
        if len(points) > 1:
            draw.line(points, fill=(0, 255, 0), width=3)
        
        # Secondary wave
        points2 = []
        offset2 = frame_num * 15 + 25
        for x in range(width):
            y = height // 2 + int(15 * math.sin((x + offset2) * 0.08)) - 15
            points2.append((x, y))
        
        if len(points2) > 1:
            draw.line(points2, fill=(0, 200, 100), width=2)
        
        # Tertiary wave
        points3 = []
        offset3 = frame_num * 15 + 50
        for x in range(width):
            y = height // 2 + int(12 * math.sin((x + offset3) * 0.08)) + 15
            points3.append((x, y))
        
        if len(points3) > 1:
            draw.line(points3, fill=(0, 150, 150), width=2)
        
        # Convert to PhotoImage
        photo = ImageTk.PhotoImage(img)
        sound_wave_frames.append(photo)


def animate_sound_wave():
    """Animate sound wave while Jarvis is speaking."""
    global current_frame, animation_running
    
    if not animation_running or not sound_wave_frames:
        return
    
    # Update animation frame
    current_frame = (current_frame + 1) % len(sound_wave_frames)
    animation_label.config(image=sound_wave_frames[current_frame])
    animation_label.image = sound_wave_frames[current_frame]
    
    # Schedule next frame - smooth animation
    if animation_running:
        root.after(80, animate_sound_wave)


def start_sound_animation():
    """Start sound wave animation."""
    global animation_running, current_frame
    
    animation_running = True
    current_frame = 0
    animation_label.pack(pady=10)
    animate_sound_wave()


def stop_sound_animation():
    """Stop sound wave animation."""
    global animation_running
    
    animation_running = False
    animation_label.pack_forget()


# ============================================================================
# INPUT HANDLING FUNCTIONS
# ============================================================================

def get_user_input():
    """
    Get the current text from input field and clear it.

    Returns:
        str: User input text
    """
    user_input = masukan.get().strip()
    masukan.delete(0, END)
    return user_input


def focus_input():
    """Set focus to the input field."""
    masukan.focus()


# ============================================================================
# GUI INITIALIZATION FUNCTIONS
# ============================================================================

def init_window():
    """Initialize and configure the root Tkinter window."""
    global root
    root = Tk()
    root.title(WINDOW_TITLE)
    root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    root.configure(bg=COLOR_PRIMARY)


def setup_title():
    """Create and setup title section."""
    title_font = tkFont.Font(family="Arial", size=20, weight="bold")
    title_label = Label(root, text="🤖 JARVIS AI ASSISTANT", font=title_font,
                       bg=COLOR_PRIMARY, fg=COLOR_GREEN)
    title_label.pack(pady=15)

    # Status Label
    global status_label
    status_label = Label(root, text="Status: Ready | Voice: Enabled",
                        font=FONT_STATUS, bg=COLOR_PRIMARY, fg=COLOR_YELLOW)
    status_label.pack()


def setup_main_content():
    """Create main content area with image and chat display."""
    global animation_label
    
    # Main frame
    main_frame = Frame(root, bg=COLOR_PRIMARY)
    main_frame.pack(fill=BOTH, expand=True, padx=15, pady=10)

    # Left frame - Image & Animation
    left_frame = Frame(main_frame, bg=COLOR_SECONDARY, width=200)
    left_frame.pack(side=LEFT, fill=BOTH, padx=(0, 10))
    left_frame.pack_propagate(False)

    try:
        foto = PhotoImage(file="jar.png")
        fotone = Label(left_frame, image=foto, bg=COLOR_SECONDARY)
        fotone.image = foto
        fotone.pack(pady=10)
    except Exception as e:
        placeholder = Label(left_frame, text="🤖\n[Avatar]\nLoading", 
                           font=("Arial", 10), bg=COLOR_SECONDARY, fg=COLOR_GRAY)
        placeholder.pack(pady=10)

    # Animation label for sound wave - larger display
    animation_label = Label(left_frame, bg=COLOR_SECONDARY, relief=FLAT)

    # Status indicator during speech
    speech_status = Label(left_frame, text="", font=("Arial", 9), 
                         bg=COLOR_SECONDARY, fg=COLOR_GREEN)
    speech_status.pack(pady=5)

    # Right frame - Chat display
    right_frame = Frame(main_frame, bg=COLOR_SECONDARY)
    right_frame.pack(side=RIGHT, fill=BOTH, expand=True)

    chat_label = Label(right_frame, text="💬 Conversation", font=FONT_LABEL,
                      bg=COLOR_SECONDARY, fg=COLOR_GREEN)
    chat_label.pack(pady=(0, 5))

    global chat_display
    chat_display = scrolledtext.ScrolledText(right_frame, height=15, width=60,
                                            bg=COLOR_DARK, fg=COLOR_GREEN,
                                            font=FONT_CHAT, wrap=WORD,
                                            state=DISABLED, insertbackground=COLOR_GREEN)
    chat_display.pack(fill=BOTH, expand=True, padx=5, pady=5)


def setup_input_area(send_callback):
    """
    Create and setup input section.

    Args:
        send_callback: Function to call when send button is clicked
    """
    input_frame = Frame(root, bg=COLOR_PRIMARY)
    input_frame.pack(fill=X, padx=15, pady=10)

    input_label = Label(input_frame, text="📝 Your Input (Press Shift+Up or Click Send):",
                       font=FONT_STATUS, bg=COLOR_PRIMARY, fg=COLOR_CYAN)
    input_label.pack(anchor=W, pady=(0, 5))

    # Input entry area
    input_inner_frame = Frame(input_frame, bg=COLOR_PRIMARY)
    input_inner_frame.pack(fill=X)

    global masukan
    masukan = Entry(input_inner_frame, font=FONT_INPUT, bg=COLOR_SECONDARY,
                   fg=COLOR_GREEN, insertbackground=COLOR_GREEN, relief=FLAT, bd=2)
    masukan.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 10))

    # Send button
    send_btn = Button(input_inner_frame, text="📤 Send", command=send_callback,
                     bg=COLOR_GREEN, fg="#000000", font=("Arial", 10, "bold"),
                     relief=RAISED, bd=2, padx=15, pady=5, cursor="hand2")
    send_btn.pack(side=RIGHT)

    # Key bindings
    masukan.bind("<Shift-Up>", lambda e: send_callback())
    masukan.bind("<Return>", lambda e: send_callback() if masukan.get().strip() else None)


def build_gui(send_callback):
    """
    Build complete GUI with all components.

    Args:
        send_callback: Function to call when user sends message
    """
    init_window()
    load_sound_wave_assets()
    setup_title()
    setup_main_content()
    setup_input_area(send_callback)
    focus_input()


def start_event_loop():
    """Start the Tkinter event loop."""
    root.mainloop()


def close_gui():
    """Close the GUI window."""
    if root:
        root.quit()
