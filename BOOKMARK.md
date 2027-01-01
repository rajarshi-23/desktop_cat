# Desktop Cat | Resume here

**M2 | Motion** is active on `feature/animations`, tracking `origin/feature/animations`. M1 merged via PR #1 at `fdb229e`. The owner chose walk v2 at `dd39c8a` and liked the standing turn at `2d7ec5f`. M2 remains open.

## Animation inventory | 2027-01-01

| Ready | What to review |
| --- | --- |
| [Eight idle views](previews/idle/idle_views.png) | Standing and sitting facing left, right, front and back. Cat Studio exports static PNGs. Six coats, independent eyes and compatible tails. |
| [Side walk](previews/motion/ginger_walk.gif) | Six frames per direction, six pixels of travel per frame. The Windows demo walks and turns only. |
| [Standing turn](previews/motion/turn.gif) | Nine frames each way through the front pose. [Previous loop](previews/comparisons/ginger_before_turn.gif). |
| [Sit down and rise](previews/motion/frames_2x.png) | Side views. Play `motion("Sit", frame)` from 0 to 4 to sit, then reverse to stand. The sixth image in each sit row shows the closed eyes. |
| [Blink and tail sway](previews/motion/sequence.gif) | Standing and sitting side views. Open and closed eyes, with a 120 ms closure in this loop. Tail sway ranges from -4 to 4. |

## Still to draw or connect

- **Suggested next art** is seated paw licking, then yawning. A half-closed eyelid for slow blinks and front-facing blinks are also candidates.
- **Roadmap art** includes petting reactions and hearts, brushing and feeding, curling up, sleeping and waking. Suggested additions include lying down, breathing and stretching.
- **Optional reference ideas** include meowing, scratching, paw swipes, hissing, standing on hind legs, walking toward or away from the viewer, running and jumping. Ear twitches and cursor tracking are also ideas. Black coat lightening remains deferred.
- **M3 integration** will connect the existing walk, sit, idle, rise and departure frames to the bell, summon and resummon controls. See [ROADMAP.md](ROADMAP.md) for window behaviour and later milestones.

## Checks and playback

- On 2027-01-01 verified five distinct sit frames, idle endpoints and closed eyes for all six coats on both sides. Checked Ginger's idle and transition pixels in the full GIF, including four blinks.
- Previous checks passed 18 unit tests, Studio exports, desktop turns and restart. All 144 walking frames matched the previous loop. Keep the transparent 96 x 96 canvas and paw baseline at row 89.
- Verified both launches inside `desktop_cat/`, 18 unit tests and the Studio export smoke test. Click Ginger to quit. See `tools/motion_preview.py` for timing.
- Private files in `references/` include the stance, pose sheet and dog video. For later motion work see 00:14-00:18 and 00:32-00:33. Keep these files and local preferences outside Git.

## Quick start

Inside `desktop_cat/` run `python main.py` for Studio or `python main.py --walk` for Ginger. From the root use `python -m desktop_cat.main` with the same options. See [README.md](README.md) for setup and checks.

Check `git status -sb` and `git branch -vv`. Follow [AGENTS.md](AGENTS.md) and [ROADMAP.md](ROADMAP.md). Keep commits local until publishing is authorized. Preserve `pre-cleanup`. After approval and publication, target `main` with a pull request and leave merging to the owner.
