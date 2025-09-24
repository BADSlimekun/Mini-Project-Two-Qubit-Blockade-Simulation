import sys, pathlib
sys.path.append(str(pathlib.Path(__file__).resolve().parent / "src"))

from rydberg.sweep import main

if __name__ == "__main__":
    main()
