"""A single round trip between two screen positions, in native pixels."""
from .motion import STEP, motion
from .turn import turn

TURN_MS = (120, 80, 80, 80, 130, 80, 80, 80, 100)


def patrol(width, *, facing='Right', **options):
    """Yield (left edge, sprite, milliseconds) with equal margins at both ends."""
    steps = (width - 96) // STEP
    if steps < 1:
        raise ValueError("The walking area must fit the sprite and one step")
    left = (width - 96 - steps * STEP) // 2
    right = left + steps * STEP
    legs = (
        ('Right', left, right, STEP), ('Left', right, left, -STEP)
    )
    for side, start, end, delta in (legs[::-1] if facing == 'Left' else legs):
        for i, x in enumerate(range(start, end, delta)):
            yield x, motion('Walk', i % 6, facing=side, **options), 100
        for frame, delay in enumerate(TURN_MS):
            yield end, turn(frame, side, **options), delay
