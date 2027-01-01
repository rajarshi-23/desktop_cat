"""Slow blink for a seated cat facing the viewer."""
from .idle import straight_view
from .sprite_generator import validate


BLINK_MS = (950, 70, 120, 90, 650)
SIDE_BLINK_MS = 80


def slow_blink(frame, *, coat="Ginger", left="Green", right=None, tail=None, style=1,
               sway=0, ear=0):
    if not isinstance(frame, int) or not 0 <= frame < len(BLINK_MS):
        raise ValueError("Expected blink frame 0..4")
    if any(not isinstance(v, int) or abs(v) > 4 for v in (sway, ear)):
        raise ValueError("Expected tail and ear offsets in -4..4")
    right, tail = validate(coat, left, right, tail, style, "Front", "Sitting")
    if frame == 2:
        left = right = None
    return straight_view(coat, left, right, tail, style, True, False,
                         sleepy=frame in (1, 3), sway=sway, ear=ear).copy()
