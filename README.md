# Desktop Cat

Cat Studio builds a transparent 96 x 96 pixel cat from drawing instructions. Choose one of six coats, set the eyes independently, and switch between sitting and standing in four directions.

![Idle views](previews/idle/idle_views.png)

## Run Desktop Cat

Open PowerShell in `desktop_cat/`. With Python and Tkinter installed, run `python -m pip install -r ../requirements.txt` once to install Pillow.

| Start | Inside `desktop_cat/` | From the repository root |
| --- | --- | --- |
| Cat Studio | `python main.py` | `python -m desktop_cat.main` |
| Ginger on Windows | `python main.py --walk` | `python -m desktop_cat.main --walk` |

## Side motion

Watch the [animation loop](previews/motion/sequence.gif) or inspect the [frames](previews/motion/frames_2x.png). Each coat has a walk row followed by the sit transition and blink. Cat Studio displays static poses.

Watch [Ginger walk](previews/motion/ginger_walk.gif) or use the Windows command above. Ginger walks along the bottom of the primary work area in an always-on-top window. Click Ginger to close the preview.

Preview the [standing turn](previews/motion/turn.gif) or [both frame rows](previews/motion/turn.png). Use `from desktop_cat.rendering import turn` and call `turn(frame, facing="Left")` for frames 0 through 8. The starting direction can also be `"Right"`. Frame 4 is the approved front pose.

Use `from desktop_cat.rendering import motion`. [motion.py](desktop_cat/rendering/motion.py) accepts the same coat, eye, style and tail options as `render` for Left and Right. For `motion("Walk", frame)`, cycle through 0 to 5 and move six pixels in the facing direction per frame. For `motion("Sit", frame)`, play 0 to 4 and move two pixels per frame to hold the forepaw in place. Reverse both to rise. Use `motion("Sitting", blink=True, sway=2)` or `"Standing"` for idle frames. Sway ranges from -4 to 4.

## Follow one sprite through the code

1. [main.py](desktop_cat/main.py) calls `launch()` in [ui/studio.py](desktop_cat/ui/studio.py). The Studio class builds the controls. Every selection calls `refresh()`.
2. [rendering/sprite_generator.py](desktop_cat/rendering/sprite_generator.py) validates the choices in `render()`. Front and back go to `straight_view()`. Side views go to `standing()` or `seated()`. The left view uses the left eye and mirrors the profile.
3. The drawing functions build separate layers for the body, head and tail. The renderer caches finished poses and returns an independent image.
4. [ui/preview.py](desktop_cat/ui/preview.py) displays the sprite at actual size and at 4x on a checkerboard. `Studio.save()` exports the original transparent pixels.

To use the renderer directly, run this in Python from the project root.

```python
from desktop_cat.rendering import render

cat = render("Calico", left="Blue", right="Amber", pose="Sitting", facing="Front")
cat.save("calico.png")
```

## Where to edit the art

All drawing code lives in [desktop_cat/rendering](desktop_cat/rendering/).

| File | What to look for |
| --- | --- |
| [__init__.py](desktop_cat/rendering/__init__.py) | Public imports for the app and tools |
| [sprite_generator.py](desktop_cat/rendering/sprite_generator.py) | Pose and direction choices, input validation and routing |
| [palette.py](desktop_cat/rendering/palette.py) | Fur shades, eye colors, available coats, compatible tails and defaults |
| [layers.py](desktop_cat/rendering/layers.py) | `layer()` creates a mask. `paint()` turns its numbers into fur, patches and outlines. Zero is transparent, 1 through 6 are fur tones and 7 marks toes |
| [heads.py](desktop_cat/rendering/heads.py) | Shared eye shape, profile head, neck overlap and front and rear heads |
| [tail_shapes.py](desktop_cat/rendering/tail_shapes.py) | Tail curves, taper, rings, highlights and white tips |
| [standing.py](desktop_cat/rendering/standing.py) | Standing side views, including the staggered legs |
| [sitting.py](desktop_cat/rendering/sitting.py) | Sitting side views, folded haunch, paws and body patches |
| [idle.py](desktop_cat/rendering/idle.py) | Front and back views for both poses, including leg geometry and patch placement |

For example, adjust the spacing of the seated front paws in `idle.legs()`. To change the color of the lines between white toes across poses, edit `layers.paint()`.

## Previews and checks

Run the commands in this section from the repository root. Use `python -m tools.preview` to rebuild current previews with [tools/preview.py](tools/preview.py).

- [idle/](previews/idle/) holds the overview and two transparent sheets. Rows are sitting then standing. Columns are front, back, left and right.
- [sitting/](previews/sitting/) and [standing/](previews/standing/) hold coat grids, desktop previews and native size examples. Sitting also includes white background checks.
- [comparisons/](previews/comparisons/) holds historical snapshots. The preview tool leaves them alone.

| Command | Coverage |
| --- | --- |
| `python -m unittest discover` | [test_sprite.py](desktop_cat/tests/test_sprite.py) checks idle poses and [test_motion.py](desktop_cat/tests/test_motion.py) checks contact, frame bounds, eyes, mirroring and transitions |
| `python -m desktop_cat.tests.studio_smoke` | [studio_smoke.py](desktop_cat/tests/studio_smoke.py) opens the editor on a desktop and compares all eight exported PNGs with the selected images |

## Other folders

- [BOOKMARK.md](BOOKMARK.md) gives the current checkpoint. [ROADMAP.md](ROADMAP.md) tracks milestones. [AGENTS.md](AGENTS.md) contains the project workflow.
- `references/` holds private local inspiration. `build/` holds local work files. Git ignores both.
- Under `desktop_cat/`, `animations/`, `core/`, `interactions/`, `assets/` and `data/` are reserved for future work. Local preferences stay outside Git.
