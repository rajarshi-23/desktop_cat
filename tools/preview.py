"""Regenerate current previews. Historical comparisons are kept separately."""
from pathlib import Path

from .motion_preview import preview_motion
from PIL import Image, ImageDraw
from desktop_cat.rendering import POSES, coats, eyes, render
from desktop_cat.rendering.palette import outline

PREVIEWS = Path(__file__).resolve().parents[1] / 'previews'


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
    folder = PREVIEWS / pose.lower()
    prefix = pose.lower()
    sheet.save(folder / f'{prefix}_coats.png')
    desktops.save(folder / f'{prefix}_desktops.png')
    render(pose=pose).save(folder / f'{prefix}_ginger_96.png')


def idle_sheet(coat, eye):
    sheet = Image.new('RGBA', (384, 192))
    for row, pose in enumerate(('Sitting', 'Standing')):
        for col, facing in enumerate(('Front', 'Back', 'Left', 'Right')):
            sheet.paste(render(coat, eye, pose=pose, facing=facing), (96 * col, 96 * row))
    return sheet


def white_sitting_preview(filename, rows):
    board = Image.new('RGB', (1152, 400 * len(rows)), 'white')
    for row, (coat, eye, style) in enumerate(rows):
        y = row * 400
        for i, facing in enumerate(('Front', 'Right', 'Left', 'Back')):
            cat = render(coat, eye, pose='Sitting', facing=facing, style=style)
            board.paste(cat, (288 * i + 96, y + 4), cat)
            tile = cat.resize((288, 288), Image.Resampling.NEAREST)
            board.paste(tile, (288 * i, y + 106), tile)
    board.save(PREVIEWS / 'sitting' / filename)


def idle_preview():
    board = Image.new('RGB', (448, 448), '#accbc9')
    board.paste('#fbf7ef', (0, 224, 448, 448))
    for i, (coat, eye) in enumerate((('Ginger', 'Green'), ('Black', 'Amber'))):
        sheet = idle_sheet(coat, eye)
        sheet.save(PREVIEWS / 'idle' / f'idle_{coat.lower()}.png')
        for row in range(2):
            for col in range(4):
                x, y = col * 96, row * 96
                tile = sheet.crop((x, y, x + 96, y + 96))
                board.paste(tile, (col * 112 + 8, i * 224 + row * 112 + 8), tile)
    board.save(PREVIEWS / 'idle' / 'idle_views.png')


def main():
    for folder in ('standing', 'sitting', 'idle'):
        (PREVIEWS / folder).mkdir(parents=True, exist_ok=True)
    preview_motion(PREVIEWS / 'motion')
    idle_preview()
    white_sitting_preview('sitting_white.png', [('White', 'Blue', 1)])
    for style, name in ((1, 'classic'), (2, 'spotted')):
        white_sitting_preview(f'sitting_{name}_white.png',
                              [('Black and white', 'Copper', style), ('Calico', 'Hazel', style)])
    for pose in POSES:
        preview(pose)


if __name__ == '__main__':
    main()
