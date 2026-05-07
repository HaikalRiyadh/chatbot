# ============================================================================
# JARVIS AI ASSISTANT - Main Application
# ============================================================================
# Main entry point and bot logic for the Jarvis AI chatbot application.

import time
import aiml
import os
import threading

import gui

# ============================================================================
# PYTHON 3.8+ COMPATIBILITY FIX
# ============================================================================
# Fix untuk Python 3.8+ (time.clock() sudah dihapus)
if not hasattr(time, 'clock'):
    time.clock = time.time

# ============================================================================
# CONFIGURATION & CONSTANTS
# ============================================================================

# Voice Settings
VOICE_SPEED = 150  # 50-200
VOICE_PITCH = 50   # 0-99
VOICE_DELAY = 0.3  # Delay between sentences

# AIML Knowledge Base
KNOWLEDGE_BASE = "jarvis.aiml"


# ============================================================================
# GLOBAL VARIABLES
# ============================================================================

bot = None


# ============================================================================
# VOICE & AUDIO FUNCTIONS
# ============================================================================

def speak_with_split(text):
    """
    Convert text to speech with proper sentence splitting.

    Splits long text into sentences for natural speech output.
    Each sentence is separated by a delay for better audio quality.

    Args:
        text (str): The text to be spoken
    """
    sentences = []
    current = ""

    for char in text:
        current += char
        if char in '.!?':
            sentences.append(current.strip())
            current = ""

    if current.strip():
        sentences.append(current.strip())

    for sentence in sentences:
        if sentence:
            try:
                safe_sentence = sentence.replace('"', '\\"')
                os.system(f'.\\espeak.exe -s {VOICE_SPEED} -p {VOICE_PITCH} "{safe_sentence}" 2>nul')
                time.sleep(VOICE_DELAY)
            except Exception as e:
                print(f"Error speaking: {e}")


# ============================================================================
# BOT INITIALIZATION
# ============================================================================

def init_bot():
    """Initialize AIML bot and load knowledge base."""
    global bot
    bot = aiml.Kernel()
    bot.learn(KNOWLEDGE_BASE)


# ============================================================================
# MESSAGE HANDLING
# ============================================================================

def handle_user_input():
    """
    Process user input, get bot response, and display it.

    This function:
    1. Gets user input from GUI
    2. Gets bot response from AIML kernel
    3. Displays bot response
    4. Speaks the response using espeak in background
    """
    user_input = gui.get_user_input()

    if not user_input:
        return

    # Display user message
    gui.display_message("You", user_input)

    # Get response from bot
    response = bot.respond(user_input)

    # Display bot response
    gui.display_message("Jarvis", response)

    # Start animation and speak response in background thread
    gui.start_sound_animation()
    thread = threading.Thread(target=speak_with_animation, args=(response,), daemon=True)
    thread.start()


def speak_with_animation(text):
    """
    Speak text with sound wave animation.

    Args:
        text (str): Text to speak
    """
    speak_with_split(text)
    gui.stop_sound_animation()


# ============================================================================
# STARTUP FUNCTIONS
# ============================================================================

def startup_greeting():
    """Display greeting message on application startup."""
    time.sleep(1)  # Wait for GUI to load
    greeting = bot.respond("HELLO")
    gui.display_message("Jarvis", greeting)
    gui.start_sound_animation()
    thread = threading.Thread(target=speak_with_animation, args=(greeting,), daemon=True)
    thread.start()


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

def main():
    """Initialize and run the Jarvis AI Assistant application."""
    # Initialize bot
    init_bot()

    # Build GUI with input handler callback
    gui.build_gui(send_callback=handle_user_input)

    # Run startup greeting in background thread
    startup_thread = threading.Thread(target=startup_greeting, daemon=True)
    startup_thread.start()

    # Start GUI event loop
    gui.start_event_loop()


if __name__ == "__main__":
    main()
