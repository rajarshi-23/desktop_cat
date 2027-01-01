"""Validate sprite choices and dispatch to the requested view."""
from PIL import Image

from .palette import coats, default_tail, eyes, outline, tails
from .idle import straight_view
from .sitting import seated
from .standing import standing


POSES = ("Standing", "Sitting")
DIRECTIONS = ("Right", "Left", "Front", "Back")


def render(coat="Ginger", left="Green", right=None, tail=None, style=1,
           facing="Right", pose="Standing"):
    """Return an independent 96x96 RGBA image. Eye names refer to the cat's sides."""
    right, tail = validate(coat, left, right, tail, style, facing, pose)
    if facing in ("Front", "Back"):
        back = facing == "Back"
        if back:
            left = right = None  # Eye colors cannot affect a cached rear view.
        return straight_view(coat, left, right, tail, style, pose == "Sitting", back).copy()

    eye = right if facing == "Right" else left
    draw = seated if pose == "Sitting" else standing
    profile = draw(coat, eye, tail, style)
    if facing == "Left":
        return profile.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    return profile.copy()


def validate(coat, left, right, tail, style, facing, pose="Standing"):
    if coat not in coats:
        raise ValueError("Unknown coat")
    if right is None:
        right = left
    if left not in eyes or right not in eyes:
        raise ValueError("Unknown eye color")
    if tail is None:
        tail = default_tail(coat)
    if tail not in tails(coat):
        raise ValueError("Tail incompatible with coat")
    if style not in (1, 2):
        raise ValueError("Unknown patch layout")
    if facing not in DIRECTIONS:
        raise ValueError("Unknown direction")
    if pose not in POSES:
        raise ValueError("Unknown pose")

    return right, tail
