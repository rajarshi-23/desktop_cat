# Desktop Cat working guidelines

Read BOOKMARK.md first. Check git status -sb and the active milestone in ROADMAP.md. Preserve unrelated edits. Keep the bookmark concise enough to resume without surveying the repository.

- Keep sprite geometry, coat rules and rendering in desktop_cat/rendering. Keep Tkinter in desktop_cat/ui. Use python -m desktop_cat.main from the root.
- Preserve crisp pixels, alpha, the 96 px canvas, paw baseline and independent eye choices when editing the standing sprite. Review new art at actual size and enlarged. Keep the prior comparison available.
- Run python -m unittest discover after renderer changes. For UI changes also run python -m desktop_cat.tests.studio_smoke on a desktop. Refresh the previews with python -m tools.preview after intentional art changes.
- Keep private reference files and local preferences outside Git. Use the references for visual guidance.
- Update BOOKMARK.md and ROADMAP.md manually at meaningful checkpoints. Record tests actually run. Only the owner can approve M1.

## Git workflow

- Keep `main` stable. Use one focused `feature/<name>` branch per milestone. Resume the active branch in BOOKMARK.md and verify its upstream with `git branch -vv`.
- Review the diff, run relevant checks, stage only intended paths and inspect `git diff --cached`. Make focused commits with descriptive messages.
- Keep changes local unless the owner authorizes publishing. Use `git push -u origin HEAD` for the first push and `git push` thereafter. Preserve `pre-cleanup`. If a push is rejected, inspect the divergence and avoid force-pushing.
- After milestone approval, use a GitHub pull request targeting `main`. Leave merging to the owner unless explicitly delegated. After merge, start from a clean working tree, run `git switch main` and `git pull --ff-only`, then `git switch -c feature/<name>`. Update BOOKMARK.md and ROADMAP.md for the new milestone.
