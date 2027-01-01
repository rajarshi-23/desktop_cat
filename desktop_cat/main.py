import argparse

if __name__ == "__main__" and not __package__:
    # Direct script launch from inside desktop_cat/.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


def main():
    parser = argparse.ArgumentParser(description="Open Cat Studio.")
    parser.add_argument("--walk", action="store_true", help="Run Ginger's Windows walk demo instead.")
    args = parser.parse_args()

    if args.walk:
        from desktop_cat.ui.ginger_walk import launch
    else:
        from desktop_cat.ui.studio import launch

    launch()


if __name__ == "__main__":
    main()
