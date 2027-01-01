# Desktop Cat

Create a pixel cat in Cat Studio or watch Ginger walk across your Windows desktop. These are two separate demos. Ginger uses a fixed coat and appearance.

## Quick start on Windows

Download the repository ZIP and extract it. Open PowerShell in the folder containing this README. With Python 3.11 and Tkinter installed, run these commands to install Pillow and open Cat Studio.

```powershell
python -m pip install -r requirements.txt
cd desktop_cat
python main.py
```

Choose a coat, set each eye color independently, and try sitting or standing in four directions. **Randomize** gives you a new combination. **Export transparent PNG** saves the cat at its original 96 × 96 pixels.

## Make a GIF in Cat Studio

Choose any of the six coats, then set the eyes, tail and patch layout where available. Click **Export animated GIF**, choose a loop and save it. Open the saved GIF in a browser to watch it.

| Loop | What happens |
| --- | --- |
| Walk and turn | Your cat walks back and forth, turning at both ends. |
| Walk, sit and rise | Your cat walks in, sits, blinks, sways its tail, stands and walks away. |
| Turn close-up | Your cat turns through the front view at 3× size. |
| Paw lick (front) | Your seated cat closes its eyes and licks a raised paw twice. |
| Yawn (front) | Your seated cat flicks one ear as its mouth closes. Each export randomly picks the left or right ear for the whole loop. |
| Slow blink (front) | Your seated cat lowers its eyelids, pauses with eyes closed and slowly opens them again. |
| Sit and rise (front) | Your cat sits facing you, curls its tail beside its paws and stands again. |
| Relaxed idle (front) | Your seated cat sways its tail, flicks either ear and blinks occasionally. Each export creates a new 12-second loop. |
| Scratch both ears (front) | Your cat scratches behind each ear with the hind paw on that side. Its tail curls to the opposite side. |

Loops marked **(front)** always face the viewer. For the other loops, set **Facing** to **Left** to start facing left. All other views start facing right. Each GIF has its own poses and a solid background. The Studio preview and transparent PNG use your selected pose and view.

## Try the walking demo

Close Studio, then run this command in the same PowerShell window from inside `desktop_cat/`.

```powershell
python main.py --walk
```

Ginger walks along the bottom of your primary screen and turns at each edge. **Click Ginger to quit.**

## Run from the repository root

| Action | Command |
| --- | --- |
| Open Cat Studio | `python -m desktop_cat.main` |
| Start Ginger on Windows | `python -m desktop_cat.main --walk` |
| Run unit tests | `python -m unittest discover` |
| Check all eight PNG views and nine GIF exports on a desktop | `python -m desktop_cat.tests.studio_smoke` |
