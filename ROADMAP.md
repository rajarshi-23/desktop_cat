# Desktop Cat roadmap

Check each item after verification.

## M1 | Standing and sitting sprites (complete)

- [x] Compare desktop sizes and choose a native 96 x 96 canvas.
- [x] Implement the standing profile, softer eye, raised neck and curved coat patches.
- [x] Support both directions, independent eye colors, compatible tails and PNG export.
- [x] Verify 750 configurations in both directions and test export.
- [x] Review at 1x against light and dark backgrounds. Refine black fur contrast and clean up classic nape patches.
- [x] Prototype a static sitting pose for idle and verify pose selection and PNG export in Cat Studio.
- [x] Refine the sitting expression and leg placement. Save a [before and after comparison](previews/comparisons/sitting_comparison.png) for owner review.
- [x] Share eyes across poses and add [front, back and side idle views](previews/idle/idle_views.png) to Cat Studio.
- [x] Refine front leg contours, standing hind legs and rear tail placement. [Compare idle poses](previews/comparisons/idle_comparison.png).
- [x] Improve leg and paw contrast on the [white seated cat against white](previews/sitting/sitting_white.png).
- [x] Extend seated white shading to black-and-white and calico coats and fix the classic back speck in both directions.
- [x] Darken [white paw details](previews/comparisons/paw_comparison.png) in sitting and standing views.
- [x] Address owner feedback on silhouette, expression and coat edges across all eight idle poses.
- [x] Organize renderer modules and previews, document [code navigation](README.md) and compare all 6,000 renders against `87ae2cf`.
- [x] Owner approved [all eight idle views](previews/idle/idle_views.png) at `6e34240` on 2026-12-28.

## M2 | Motion

The owner chose walk v2 and liked the standing turn. See the [animation inventory](BOOKMARK.md) for frame coverage, previews and ideas for future art.

- [x] Build a [frame preview](previews/motion/frames.png) and try a six-frame side walk in both directions. Check for sliding paws during travel and coat continuity across the loop.
- [x] Match the walking shoulder and haunch to the idle profile. [Compare both passes](previews/comparisons/walk_legs.png).
- [x] Animate sitting down and standing up. Review the [full loop](previews/motion/sequence.gif) with walk, stop, sit, rise and leave sequence.
- [x] Add occasional blinks and gentle tail movement while sitting and standing.
- [x] Launch Studio and the Windows walk demo directly inside `desktop_cat/` with `python main.py` and `python main.py --walk`. Verify both windows and document [launch commands](README.md).
- [x] Preview the chosen walk with [Ginger alone](previews/motion/ginger_walk.gif) and test a standalone Windows desktop loop.
- [x] Add [standing turns](previews/motion/turn.gif) through the front pose in both directions and check desktop playback.

## M3 | Windows companion

- [ ] Build a transparent corner window with a bell above the taskbar. Test click-through gaps, focus and display scaling.
- [ ] Connect summon, walk in, sit, leave and resummon states. Provide an exit control.

## M4 | Bonding and moods

- [ ] Detect petting strokes and show relaxed reactions and hearts.
- [ ] Add happiness gain, inactivity decay, boredom, a grace period and departure. Test transitions with a controllable clock.

## M5 | Care and idle behaviour

- [ ] Add brushing and feeding with cooldowns and reaction animations.
- [ ] Add curling up, sleeping and waking. Consider belly rubs and play.

## M6 | Preferences and release

- [ ] Save the cat profile locally and add tray controls, monitor selection and optional startup.
- [ ] Measure idle resource use and verify fullscreen behaviour.
- [ ] Keep previews, historical comparisons and development files in the GitHub repository for backup.
- [ ] Package only the Windows desktop executable and `README.md` in the release download. Verify the contents and test the app on a clean machine.
