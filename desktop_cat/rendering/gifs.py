"""Looping GIFs using the same sprite options as Cat Studio."""
from PIL import Image

from .blink import BLINK_MS, SIDE_BLINK_MS, slow_blink
from .front_idle import front_idle_loop
from .front_sit import front_sit_loop
from .grooming import lick_paw
from .motion import STEP, motion
from .patrol import TURN_MS, patrol
from .scratch import scratch_loop
from .turn import turn
from .yawn import POSES as YAWN_POSES, choose_ear, yawn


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
            # Split a tail beat so the eyes reopen without advancing the body.
            delay = 120
            if i in (4, 19):
                yield stop+offset, action, 0, True, sway, SIDE_BLINK_MS
                delay -= SIDE_BLINK_MS
            yield stop+offset, action, 0, False, sway, delay
        if action == 'Sitting':
            for f in (3, 2, 1):
                yield stop+2*f, 'Sit', f, False, 0, 90
    for i in range(41):
        yield stop+i*STEP, 'Walk', i % 6, False, 0, 100


def walk(facing, **options):
    for x, cat, delay in patrol(528, facing=facing, **options):
        board = Image.new("RGB", (560, 144), "#dcebe8")
        board.paste("#aacbc6", (0, 114, 560, 144))
        board.paste(cat, (16 + x, 24), cat)
        yield board, delay


def sit(facing, **options):
    for x, action, frame, blink, sway, delay in sequence():
        board = Image.new("RGB", (384, 112), "#dcebe8")
        board.paste("#aacbc6", (0, 98, 384, 112))
        cat = motion(action, frame, facing=facing, blink=blink, sway=sway, **options)
        board.paste(cat, (x if facing == "Right" else 288 - x, 8), cat)
        yield board, delay


def close_up(facing, **options):
    opposite = "Left" if facing == "Right" else "Right"
    for side in (facing, opposite):
        # The next side starts with the final pose of this turn.
        for frame, delay in enumerate((500, *TURN_MS[1:-1])):
            cat = turn(frame, side, **options)
            board = Image.new("RGB", (112, 112), "#dcebe8")
            board.paste(cat, (8, 8), cat)
            yield board.resize((336, 336), Image.Resampling.NEAREST), delay


def _front_loop(draw, delays, options):
    return _close_up_frames((draw(i, **options), delay) for i, delay in enumerate(delays))


def _close_up_frames(frames):
    for cat, delay in frames:
        board = Image.new("RGB", (112, 112), "#dcebe8")
        board.paste(cat, (8, 8), cat)
        yield board.resize((336, 336), Image.Resampling.NEAREST), delay


def grooming(facing, **options):
    return _front_loop(lick_paw, (750, 150, 220, 160, 250, 160, 190, 550), options)


def yawning(facing, **options):
    if "ear_side" not in options:
        options["ear_side"] = choose_ear()
    return _front_loop(yawn, (pose[2] for pose in YAWN_POSES), options)


def blinking(facing, **options):
    return _front_loop(slow_blink, BLINK_MS, options)


def sitting_front(facing, **options):
    return _close_up_frames(front_sit_loop(**options))


def resting_front(facing, **options):
    return _close_up_frames(front_idle_loop(**options))


def scratching(facing, **options):
    return _close_up_frames(scratch_loop(**options))


GROOMING = "Paw lick (front)"
YAWN = "Yawn (front)"
BLINK = "Slow blink (front)"
FRONT_SIT = "Sit and rise (front)"
FRONT_IDLE = "Relaxed idle (front)"
SCRATCH = "Scratch both ears (front)"
FRONT_NAMES = {GROOMING: "paw_lick_front", YAWN: "yawn_front", BLINK: "slow_blink_front",
               FRONT_SIT: "sit_and_rise_front", FRONT_IDLE: "relaxed_idle_front",
               SCRATCH: "scratch_both_ears_front"}
ANIMATIONS = {
    "Walk and turn": walk,
    "Walk, sit and rise": sit,
    "Turn close-up": close_up,
    GROOMING: grooming,
    YAWN: yawning,
    BLINK: blinking,
    FRONT_SIT: sitting_front,
    FRONT_IDLE: resting_front,
    SCRATCH: scratching,
}


def save_gif(path, animation, facing="Right", **options):
    frames, delays = zip(*ANIMATIONS[animation](facing, **options))
    frames[0].save(path, format="GIF", save_all=True, append_images=frames[1:],
                   duration=list(delays), loop=0)
