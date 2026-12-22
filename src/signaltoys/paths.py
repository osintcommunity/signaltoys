"""Where Signal Toys keeps its state.

Git checkout (./signaltoys / Docker / python app_v2.py): everything stays next to the code
  ./config/keys.json  ./db/signaltoys.db  ./data/  ./watchlist.json  ./.env
pip install: a per-user home directory, because site-packages is not the place for state
  ~/.signaltoys/ (override with SIGNALTOYS_HOME; ~/.signalops from the earlier name is imported once)

Each path can still be overridden on its own: SIGNALTOYS_CONFIG_DIR, SIGNALTOYS_DB, DATA_DIR, WATCHLIST_DIR.
"""
import os

PKG_DIR = os.path.dirname(os.path.abspath(__file__))
_REPO = os.path.dirname(os.path.dirname(PKG_DIR))  # repo root (package lives in src/)
IN_CHECKOUT = os.path.exists(os.path.join(_REPO, "signaltoys")) and os.path.exists(os.path.join(_REPO, "pyproject.toml"))

HOME = os.path.abspath(os.path.expanduser(
    os.getenv("SIGNALTOYS_HOME") or (_REPO if IN_CHECKOUT else os.path.join("~", ".signaltoys"))))


def _import_legacy():
    """First start after pip install: carry keys, cases and scans over from ~/.signalops (the earlier name)."""
    legacy = os.path.expanduser(os.path.join("~", ".signalops"))
    if IN_CHECKOUT or os.getenv("SIGNALTOYS_HOME") or os.path.exists(HOME) or not os.path.isdir(legacy):
        return
    import shutil
    try:
        shutil.copytree(legacy, HOME, symlinks=True)
        old = os.path.join(HOME, "db", "signalops.db")
        if os.path.exists(old):
            os.replace(old, os.path.join(HOME, "db", "signaltoys.db"))
        lock = os.path.join(HOME, "config", "monitor-scheduler.lock")
        if os.path.exists(lock):
            os.remove(lock)
    except OSError:
        shutil.rmtree(HOME, ignore_errors=True)


_import_legacy()

ENV_FILE = os.path.join(HOME, ".env")


# Read at call time so values from .env (loaded by the app after this module) are honoured
def config_dir():    return os.getenv("SIGNALTOYS_CONFIG_DIR") or os.path.join(HOME, "config")
def db_path():       return os.getenv("SIGNALTOYS_DB") or os.path.join(HOME, "db", "signaltoys.db")
def data_dir():      return os.getenv("DATA_DIR") or os.path.join(HOME, "data")
def watchlist_dir(): return os.getenv("WATCHLIST_DIR") or HOME
