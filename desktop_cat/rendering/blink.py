"""Slow blink for a seated cat facing the viewer."""
from .idle import straight_view
from .sprite_generator import validate


BLINK_MS = (950, 180, 420, 220, 650)


def slow_blink(frame, *, coat="Ginger", left="Green", right=None, tail=None, style=1):
    if not isinstance(frame, int) or not 0 <= frame < len(BLINK_MS):
        raise ValueError("Expected blink frame 0..4")
    right, tail = validate(coat, left, right, tail, style, "Front", "Sitting")
    if frame == 2:
        left = right = None
    return straight_view(coat, left, right, tail, style, True, False,
                         sleepy=frame in (1, 3)).copy()
