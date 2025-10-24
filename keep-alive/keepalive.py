import pyautogui
import time
import random

def keep_alive(interval=10, jitter=5):
    """
    Jitters the mouse every `interval` seconds.
    
    :param interval: Time in seconds between jitters
    :param jitter: Max pixel distance to move the mouse
    """
    print("Keeping your MacBook alive. Press Ctrl+C to stop.")
    try:
        while True:
            # Get current position
            x, y = pyautogui.position()
            # Apply a small random jitter
            dx = random.randint(-jitter, jitter)
            dy = random.randint(-jitter, jitter)
            pyautogui.moveTo(x + dx, y + dy, duration=0.2)
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\nStopped.")

if __name__ == "__main__":
    keep_alive(interval=10, jitter=5)

