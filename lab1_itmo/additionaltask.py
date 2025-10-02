import os
import time

width = 30  # console width
snake_length = 5
frames = 50

for i in range(frames):
    os.system("cls" if os.name == "nt" else "clear")
    
    # Calculate position (bouncing effect)
    pos = i % (2 * (width - snake_length))
    if pos >= width - snake_length:
        pos = 2 * (width - snake_length) - pos
    
    # Build the line
    line = " " * pos + "\033[32m" + "■" * snake_length + "\033[0m"
    
    # Print multiple lines for better effect
    for _ in range(5):
        print(line)
    
    time.sleep(0.1)

