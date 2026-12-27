from PIL import Image, ImageDraw
from desktop_cat.rendering.sprite_generator import coats, eyes, outline, render


def preview(pose):
    sheet = Image.new('RGB', (900, 620), '#accbc9')
    desktops = Image.new('RGB', (112 * len(coats), 224), '#fbf7ef')
    desktops.paste('#191925', (0, 112, desktops.width, 224))
    for i, coat in enumerate(coats):
        eye = list(eyes)[i % len(eyes)]
        im = render(coat, eye, pose=pose)
        left = render(coat, eye, facing='Left', pose=pose)
        desktops.paste(im, (112 * i + 8, 8), im)
        desktops.paste(left, (112 * i + 8, 120), left)
        x, y = 300 * (i % 3), 310 * (i // 3)
        tile = im.resize((288, 288), Image.Resampling.NEAREST)
        sheet.paste(tile, (x + 6, y), tile)
        ImageDraw.Draw(sheet).text((x + 150, y + 292), coat, anchor='mm', fill=outline)
    prefix = 'previews/' + pose.lower()
    sheet.save(prefix + '_coats.png')
    desktops.save(prefix + '_desktops.png')
    render(pose=pose).save(prefix + '_ginger_96.png')


if __name__ == '__main__':
    for pose in ('Standing', 'Sitting'):
        preview(pose)
