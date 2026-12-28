"""A single round trip between two screen positions, in native pixels."""
from . import motion, render
from .motion import STEP


def patrol(width):
    """Yield (left edge, sprite, milliseconds) with equal margins at both ends."""
    steps = (width - 96) // STEP
    if steps < 1:
        raise ValueError("The walking area must fit the sprite and one step")
    left = (width - 96 - steps * STEP) // 2
    right = left + steps * STEP
    for facing, start, end, delta in (
        ('Right', left, right, STEP), ('Left', right, left, -STEP)
    ):
        for i, x in enumerate(range(start, end, delta)):
            yield x, motion('Walk', i % 6, facing=facing), 100
        yield end, motion('Standing', facing=facing), 180
        yield end, render(facing='Front'), 300
