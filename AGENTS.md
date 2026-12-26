# Desktop Cat working guidelines

Read BOOKMARK.md first. Check git status -sb and the active milestone in ROADMAP.md. Preserve unrelated edits. Keep the bookmark concise enough to resume without surveying the repository.

- Work in a focused feature branch from main. Keep changes local unless the owner requests publishing. Keep the pre-cleanup tag intact.
- Keep sprite geometry, coat rules and rendering in desktop_cat/rendering. Keep Tkinter in desktop_cat/ui. Use python -m desktop_cat.main from the root.
- Preserve crisp pixels, alpha, the 96 px canvas, paw baseline and independent eye choices when editing the standing sprite. Review new art at actual size and enlarged. Keep the prior comparison available.
- Run python -m unittest discover after renderer changes. For UI changes also run python -m desktop_cat.tests.studio_smoke on a desktop. Refresh the previews with python -m tools.preview after intentional art changes.
- Keep private reference files and local preferences outside Git. Use the references for visual guidance.
- Update BOOKMARK.md and ROADMAP.md manually at meaningful checkpoints. Record tests actually run. Only the owner can approve M1.
