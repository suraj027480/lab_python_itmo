def plot_first_quadrant_graph(height=12, width=12, multiplier=3):
    POINT = "\033[31m●\033[0m"  # red point
    GRID = "\033[90m·\033[0m "   # gray grid
    EMPTY = "  "

    # Determine maximum y value based on width and multiplier
    max_y = multiplier * (width - 1)
    y_step = max_y / (height - 1)

    print("Graph of y = 3x (1st Quadrant)\n")

    # Draw graph from top to bottom
    for row in range(height-1, -1, -1):
        y_value = int(round(row * y_step))
        line = f"{y_value:>3} |"  # y-axis label
        for x in range(width):
            if multiplier * x == y_value:
                line += POINT + " "
            else:
                line += GRID
        print(line)

    # Draw x-axis
    print("    +" + "---"*width)

    # Draw x-axis labels
    labels = "    "
    for x in range(width):
        labels += f"{x:^3}"
    print(labels)

# Display the graph
plot_first_quadrant_graph()
