if __name__ == "__main__" and not __package__:
    # Direct script launch from inside desktop_cat/.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from desktop_cat.ui.studio import launch

if __name__ == "__main__":
    launch()
