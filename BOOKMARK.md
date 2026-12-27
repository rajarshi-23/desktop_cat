# Desktop Cat | Resume here

**M1 is awaiting formal sign-off on `feature/sprite-polish`.** The owner is happy with all eight idle poses at `87ae2cf` and requested a code cleanup. Review [the idle views](previews/idle/idle_views.png) and [the code guide](README.md). Confirm M1 approval before publishing or starting M2. Black coat lightening is deferred.

## Checkpoint | 2026-12-28

- The renderer now separates palette, layers, heads, tails and pose geometry. Use `from desktop_cat.rendering import render`. The existing `sprite_generator.render` entry point still works.
- Compared 750 configurations across eight views to `87ae2cf`. All 6,000 RGBA outputs matched. All 17 preview files matched byte for byte after regeneration and reorganization. Nine unit tests and desktop smoke for all eight exports passed.
- Review [sitting](previews/sitting/), [standing](previews/standing/) or [historical comparisons](previews/comparisons/). The canvas is 96 x 96 with the last paw pixel at row 89.
- Private files in `references/` include the stance, pose sheet and dog video. For later motion work see 00:14-00:18 and 00:32-00:33. Keep these files and local preferences outside Git.

## Quick start

From the project root run `python -m desktop_cat.main`. See [README.md](README.md) for setup, file navigation, checks and preview generation.

Check `git status -sb` and `git branch -vv`. Follow [AGENTS.md](AGENTS.md) and [ROADMAP.md](ROADMAP.md). Keep commits local until publishing is authorized. Preserve `pre-cleanup`. After approval and publication, target `main` with a pull request and leave merging to the owner.
