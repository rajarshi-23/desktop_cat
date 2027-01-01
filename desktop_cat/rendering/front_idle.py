"""Independent gestures for a seated cat looking at the viewer."""
import random

from .blink import BLINK_MS, slow_blink


LOOP_MS = 12000


def idle_timeline(rng):
    """Merge three gesture tracks, holding still between events."""
    changes = {0: {}, LOOP_MS: {}}

    def schedule(track, start, steps):
        for value, delay in steps:
            changes.setdefault(start, {})[track] = value
            start += delay
        changes.setdefault(start, {})[track] = 0
        return start

    # The tip slows at either end. Sometimes it makes a short flick instead.
    sway = (1, 2, 3, 4, 3, 2, 1, 0, -1, -2, -3, -4, -3, -2, -1)
    start = rng.randrange(300, 900, 10)
    while start + 2000 < LOOP_MS:
        sign = rng.choice((-1, 1))
        if start > 1000 and rng.random() < .35:
            steps = [(sign*x, 70) for x in (2, 4, 3, 2, 1)]
        else:
            steps = [(sign*x, 220 if abs(x) == 4 else 100) for x in sway]
        start = schedule("sway", start, steps) + rng.randrange(700, 2300, 10)

    start = rng.randrange(1100, 3100, 10)
    while start + 1100 < LOOP_MS:
        schedule("blink", start, enumerate(BLINK_MS[1:4], 1))
        # Space blink starts independently of how long the eyelids take to move.
        start += rng.randrange(3520, 5920, 10)

    start = rng.randrange(700, 3500, 10)
    while start + 600 < LOOP_MS:
        side = rng.choice((-1, 1))
        start = schedule("ear", start, [(side, 60), (4*side, 100), (2*side, 80)])
        start += rng.randrange(1900, 4400, 10)

    state = dict(blink=0, sway=0, ear=0)
    times = sorted(changes)
    for now, end in zip(times, times[1:]):
        state.update(changes[now])
        yield state["blink"], state["sway"], state["ear"], end-now


def front_idle_loop(*, rng=None, **options):
    """A fresh sequence per call, starting and ending at seated rest."""
    for blink, sway, ear, delay in idle_timeline(rng or random):
        yield slow_blink(blink, sway=sway, ear=ear, **options), delay
