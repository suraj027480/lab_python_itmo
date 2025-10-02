RED = "\033[41m  \033[0m"    # Red background
WHITE = "\033[47m  \033[0m"  # White background

def japan_flag_():
    height = 15    # flag height
    width = 45     # flag width
    radius = 5     # red circle radius

    for i in range(height):
        row = ""
        for j in range(width):
            center_i = height // 2
            center_j = width // 2
            # Scale horizontal axis for correct circle
            distance = ((i - center_i)**2 + ((j - center_j) * 0.5)**2)**0.5
            if distance < radius:
                row += RED
            else:
                row += WHITE
        print(row)

# Display the flag
japan_flag_()



