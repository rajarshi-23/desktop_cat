"""Display a sprite at native size and at 4x over a checkerboard."""
from PIL import Image, ImageDraw, ImageTk


def display(canvas, actual, cat):
    background = Image.new("RGB", cat.size, "#b4cacc")
    draw = ImageDraw.Draw(background)
    for x in range(0, cat.width, 8):
        for y in range(0, cat.height, 8):
            if (x + y) % 16:
                draw.rectangle((x, y, x + 7, y + 7), fill="#c4d7d6")
    background.paste(cat, mask=cat)
    zoom = background.resize((cat.width * 4, cat.height * 4), Image.Resampling.NEAREST)
    # Keep references while Tk displays the images.
    for label, image in ((canvas, zoom), (actual, cat)):
        label.photo = ImageTk.PhotoImage(image)
        label.configure(image=label.photo)
