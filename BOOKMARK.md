# Desktop Cat | Resume here

**M1 remains open on `feature/sprite-polish`. Review [eight idle views](previews/idle_views.png).**
Review [classic](previews/sitting_classic_white.png), [spotted](previews/sitting_spotted_white.png) and [solid white](previews/sitting_white.png) seated cats on white. Black coat lightening is deferred. Get owner approval before M2.

## Checkpoint | 2026-12-27

- The first two rows of private `references/black cat with text reference.png` inspired four static directions. Both poses share the profile head and eye design. The older three-quarter sit is in `521d24b`. Standing previews are unchanged.
- Cat Studio exports the selected pose and direction. Preview generation also produces transparent [ginger](previews/idle_ginger.png) and [black](previews/idle_black.png) sheets, 96 px per cell.
- Extended white leg shading to both multicolor coats and fixed the classic nape speck in both profiles. Nine unit tests and `git diff --check` passed. Refreshed previews and reviewed at 1x and 3x. Compared against `6079b25` for unchanged alpha, colored fur and all eight solid black views.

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

- [Renderer](desktop_cat/rendering/sprite_generator.py) defaults to standing. Use `render(pose="Sitting")` for idle. Both poses use 96 x 96 RGBA with paws ending at row 89, six coats, independent eyes, compatible tails and two multicolor layouts.
- [Cat Studio](desktop_cat/ui/studio.py) supports randomization, both directions, actual size and enlarged previews, and transparent PNG export. This is the editor. The desktop pet is still planned.
- PNG export passed during the earlier cleanup. [The stance comparison](previews/stance_comparison.png) is a historical image.
- Local references live in `references/`. Use `reference_cat.png` for stance and the dog video around 00:14-00:18 and 00:32-00:33 for arrival and petting. These files stay outside Git.
- `main` holds the organized baseline. Use one feature branch per milestone. The local tag `pre-cleanup` preserves older generators, comparisons and the Windows sizing experiment. Inspect them with `git ls-tree --name-only pre-cleanup`.

## Git workflow

- GitHub setup is complete locally. Both `main` and `feature/sprite-polish` track their matching branches on `origin`. Check `git status -sb` and `git branch -vv` when resuming.
- On the active feature branch, review `git diff`, run relevant checks, stage intended files with `git add -- <paths>`, then review `git diff --cached` and commit with `git commit -m "<summary>"`. When authorized, use `git push` or `git push -u origin HEAD` for a new branch.
- After owner approval, open a GitHub pull request into `main` and merge after review. Once merged, run `git switch main`, `git pull --ff-only`, then `git switch -c feature/animations` for M2. Repeat with a fresh branch for each milestone.

[Roadmap](ROADMAP.md) | [Working guidelines](AGENTS.md)

When pausing again, update the status, next action, outstanding decisions and last checks here.
