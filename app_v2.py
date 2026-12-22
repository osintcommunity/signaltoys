"""Compatibility entry point for git checkouts: `python app_v2.py`, `gunicorn app_v2:app`, `import app_v2`.
The application lives in the signaltoys package (src/signaltoys/app_v2.py)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))

if __name__ == "__main__":
    from signaltoys.cli import main
    main(["--no-browser"] + sys.argv[1:])
else:
    import signaltoys.app_v2 as _real
    sys.modules[__name__] = _real
