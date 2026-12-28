# Desktop Cat | Resume here

**M2 | Motion** is active on `feature/animations`, tracking `origin/feature/animations`. M1 merged via PR #1 at `fdb229e`. The owner chose [walk v2](previews/comparisons/walk_legs.png) at `dd39c8a`. [Ginger walk](previews/motion/ginger_walk.gif) uses a brief front pose to turn. A smoother turn is a proposed next animation. Black coat lightening is deferred.

## M2 checkpoint | 2026-12-28

- Windows demo from root: `python -m desktop_cat.ui.ginger_walk`. Click Ginger to quit. Verified desktop movement, work area placement and close, 148 GIF frames, 14 unit tests and Studio smoke.
- Walk v2 shares the idle leg contours. [First loop](previews/comparisons/motion_v1.gif) preserved. Rebuilt previews, reviewed 1x and 2x, verified 124 GIF frames and reran 14 unit tests successfully.
- `rendering.motion` draws 96 px side frames. See `tools/motion_preview.py` for timing, six pixels per walk frame and two per sit frame. Paw baseline remains row 89.
- Ran 14 unit tests, desktop smoke for eight exports, direct launch smoke from `desktop_cat/` and preview regeneration. Reviewed 1x and 2x sheets. Existing previews unchanged.
- Private files in `references/` include the stance, pose sheet and dog video. For later motion work see 00:14-00:18 and 00:32-00:33. Keep these files and local preferences outside Git.

## Quick start

From the project root run `python -m desktop_cat.main`. See [README.md](README.md) for setup, file navigation, checks and preview generation.

Check `git status -sb` and `git branch -vv`. Follow [AGENTS.md](AGENTS.md) and [ROADMAP.md](ROADMAP.md). Keep commits local until publishing is authorized. Preserve `pre-cleanup`. After approval and publication, target `main` with a pull request and leave merging to the owner.
