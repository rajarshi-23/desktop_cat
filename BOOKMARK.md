# Desktop Cat | Resume here

**M2 | Motion** is active on `feature/animations`, tracking `origin/feature/animations`. M1 merged via PR #1 at `fdb229e`. Start with a frame preview and the six-frame side walk from the private reference (rows “Walk right” and “Walk left”). Compare against the [approved idle views](previews/idle/idle_views.png). Black coat lightening is deferred.

## Checkpoint | 2026-12-28

- The renderer now separates palette, layers, heads, tails and pose geometry. Use `from desktop_cat.rendering import render`. The existing `sprite_generator.render` entry point still works.
- Compared 750 configurations across eight views to `87ae2cf`. All 6,000 RGBA outputs matched. All 17 preview files matched byte for byte after regeneration and reorganization. Nine unit tests and desktop smoke for all eight exports passed.
- Review [sitting](previews/sitting/), [standing](previews/standing/) or [historical comparisons](previews/comparisons/). The canvas is 96 x 96 with the last paw pixel at row 89.
- Private files in `references/` include the stance, pose sheet and dog video. For later motion work see 00:14-00:18 and 00:32-00:33. Keep these files and local preferences outside Git.

## Quick start

From the project root run `python -m desktop_cat.main`. See [README.md](README.md) for setup, file navigation, checks and preview generation.

Check `git status -sb` and `git branch -vv`. Follow [AGENTS.md](AGENTS.md) and [ROADMAP.md](ROADMAP.md). Keep commits local until publishing is authorized. Preserve `pre-cleanup`. After approval and publication, target `main` with a pull request and leave merging to the owner.
