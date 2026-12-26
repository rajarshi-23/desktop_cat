# Desktop Cat | Resume here

**Paused at M1. The 96 px standing sprite is a candidate awaiting owner approval.**
Resume on `feature/sprite-polish`. Review [the current coats](previews/standing_coats.png) and [the last comparison](previews/stance_comparison.png) at actual size and zoomed in. Ask what still feels off before changing the art. Keep the chonky silhouette, clear four-paw stance, soft sideways gaze and curved patches. No animation work yet.

## Quick start

Run from the project root in PowerShell. The tested setup is Python 3.11 with Tkinter and Pillow 10.0.0. On a new machine install dependencies with `python -m pip install -r requirements.txt`.

| Task | Command |
| --- | --- |
| Check branch and edits | `git status -sb` |
| Open the editor | `python -m desktop_cat.main` |
| Run sprite tests | `python -m unittest discover` |
| Check editor and PNG export | `python -m desktop_cat.tests.studio_smoke` |
| Refresh current previews after art edits | `python -m tools.preview` |

## Working state

- [Renderer](desktop_cat/rendering/sprite_generator.py) draws a native 96 x 96 RGBA image. The paws end at row 89. The visible eye follows the facing direction. Six coats, five eye colors per side, conditional tails and two multicolor layouts work.
- [Cat Studio](desktop_cat/ui/studio.py) supports randomization, both directions, actual size and enlarged previews, and transparent PNG export. This is the editor. The desktop pet is still planned.
- Cleanup verification covered 750 combinations in both directions and a temporary export. Both current preview PNGs matched the original files byte for byte. The comparison is a fixed historical image.
- Local references live in `references/`. Use `reference_cat.png` for stance and the dog video around 00:14-00:18 and 00:32-00:33 for arrival and petting. These files stay outside Git.
- `main` holds the organized baseline. Use one feature branch per milestone. The local tag `pre-cleanup` preserves older generators, comparisons and the Windows sizing experiment. Inspect them with `git ls-tree --name-only pre-cleanup`.

## Git workflow

- GitHub setup is complete locally. Both `main` and `feature/sprite-polish` track their matching branches on `origin`. Check `git status -sb` and `git branch -vv` when resuming.
- On the active feature branch, review `git diff`, run relevant checks, stage intended files with `git add -- <paths>`, then review `git diff --cached` and commit with `git commit -m "<summary>"`. When authorized, use `git push` or `git push -u origin HEAD` for a new branch.
- After owner approval, open a GitHub pull request into `main` and merge after review. Once merged, run `git switch main`, `git pull --ff-only`, then `git switch -c feature/animations` for M2. Repeat with a fresh branch for each milestone.

[Roadmap](ROADMAP.md) | [Working guidelines](AGENTS.md)

When pausing again, update the status, next action, outstanding decisions and last checks here.
