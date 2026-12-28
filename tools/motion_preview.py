"""Generate motion review sheets and a desktop-scale playback loop."""
from PIL import Image, ImageDraw

from desktop_cat.rendering import motion
from desktop_cat.rendering.motion import STEP
from desktop_cat.rendering.patrol import TURN_MS, patrol
from desktop_cat.rendering.turn import turn


def turn_preview(folder):
    sheet = Image.new('RGB', (864, 192), '#fbf7ef')
    frames = []
    for row, facing in enumerate(('Left', 'Right')):
        for f in range(9):
            cat = turn(f, facing)
            sheet.paste(cat, (96*f, 96*row), cat)
            if f < 8:
                tile = Image.new('RGB', (112, 112), '#dcebe8')
                tile.paste(cat, (8, 8), cat)
                frames.append(tile.resize((336, 336), Image.Resampling.NEAREST))
    sheet.save(folder / 'turn.png')
    frames[0].save(folder / 'turn.gif', save_all=True, append_images=frames[1:],
                   duration=[500, *TURN_MS[1:-1]]*2, loop=0)


def ginger_walk(folder):
    frames, durations = [], []
    for x, cat, duration in patrol(528):
        board = Image.new('RGB', (560, 144), '#dcebe8')
        board.paste('#aacbc6', (0, 114, 560, 144))
        board.paste(cat, (16+x, 24), cat)
        frames.append(board)
        durations.append(duration)
    frames[0].save(folder / 'ginger_walk.gif', save_all=True, append_images=frames[1:],
                   duration=durations, loop=0)


def sequence():
    # Keep the near forepaw anchored as the cat sits and rises.
    for i in range(-16, 24):
        yield i*STEP, 'Walk', i % 6, False, 0, 100
    stop = 24*STEP
    for action, offset, ticks in [('Standing', 0, 8), ('Sitting', 8, 24), ('Standing', 0, 5)]:
        if action == 'Sitting':
            for f in (1, 2, 3):
                yield stop+2*f, 'Sit', f, False, 0, 90
        for i in range(ticks):
            sway = (0, 1, 2, 3, 4, 3, 2, 1, 0, -1, -2, -3, -4, -3, -2, -1)[i % 16]
            yield stop+offset, action, 0, i in (4, 19), sway, 120
        if action == 'Sitting':
            for f in (3, 2, 1):
                yield stop+2*f, 'Sit', f, False, 0, 90
    for i in range(41):
        yield stop+i*STEP, 'Walk', i % 6, False, 0, 100


def playback(folder):
    frames, durations = [], []
    for x, action, f, blink, sway, duration in sequence():
        board = Image.new('RGB', (384, 224), '#fbf7ef')
        board.paste('#191925', (0, 112, 384, 224))
        for row, coat, direction, pos in ((0, 'Ginger', 'Right', x), (1, 'Calico', 'Left', 288-x)):
            y = row*112+8
            ImageDraw.Draw(board).line((0, y+90, 383, y+90), '#938b92')
            cat = motion(action, f, coat=coat, facing=direction, blink=blink, sway=sway)
            board.paste(cat, (pos, y), cat)
        frames.append(board)
        durations.append(duration)
    frames[0].save(folder / 'sequence.gif', save_all=True, append_images=frames[1:],
                   duration=durations, loop=0, disposal=2)


def preview_motion(folder):
    folder.mkdir(parents=True, exist_ok=True)
    board = Image.new('RGB', (576, 384), '#fbf7ef')
    board.paste('#accbc9', (0, 192, 576, 384))
    for row, coat in enumerate(('Ginger', 'Calico')):
        for f in range(6):
            for y, action in ((0, 'Walk'), (96, 'Sit')):
                cat = motion(action, min(f, 4) if y else f, coat=coat, blink=bool(y and f == 5))
                board.paste(cat, (f*96, row*192+y), cat)
    board.save(folder / 'frames.png')
    board.resize((1152, 768), Image.Resampling.NEAREST).save(folder / 'frames_2x.png')
    playback(folder)
    ginger_walk(folder)
    turn_preview(folder)
