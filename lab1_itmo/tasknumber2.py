import matplotlib.pyplot as plt
import numpy as np

def diamond(center_x, center_y, size):
    # Create diamond shape as polygon vertices
    points = np.array([
        [center_x, center_y + size],
        [center_x + size, center_y],
        [center_x, center_y - size],
        [center_x - size, center_y]
    ])
    return points

fig, ax = plt.subplots()

# Parameters
size = 1.0
offset = size * 1.5

# Get points for two diamonds
diamond1 = diamond(0, 0, size)
diamond2 = diamond(offset, 0, size)

# Plot diamonds
polygon1 = plt.Polygon(diamond1, closed=True, fill=None, edgecolor='black', linewidth=5)
polygon2 = plt.Polygon(diamond2, closed=True, fill=None, edgecolor='black', linewidth=5)

ax.add_patch(polygon1)
ax.add_patch(polygon2)

# Set limits and aspect
ax.set_xlim(-2, 3)
ax.set_ylim(-2, 2)
ax.set_aspect('equal')
ax.axis('off')

plt.show()



