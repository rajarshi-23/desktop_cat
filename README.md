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
| Check all eight PNG exports on a desktop | `python -m desktop_cat.tests.studio_smoke` |
