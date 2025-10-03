from PIL import Image, ImageDraw


def diamond(center_x, center_y, size):
    return [
        (center_x, center_y - size),
        (center_x + size, center_y),
        (center_x, center_y + size),
        (center_x - size, center_y)
    ]


def main():
    width, height = 500, 300
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)

    size = 50
    offset = int(size * 1.5)

    center_x, center_y = 150, 150

    diamond1 = diamond(center_x, center_y, size)
    diamond2 = diamond(center_x + offset, center_y, size)

    draw.polygon(diamond1, outline="black", width=5)
    draw.polygon(diamond2, outline="black", width=5)

    image.show()
    image.save("diamonds.png")


if __name__ == "__main__":
    main()




