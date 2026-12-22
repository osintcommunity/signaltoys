"""`signaltoys` command: start the workbench (default) or `signaltoys doctor`."""
import argparse
import os
import sys

FREE_SOURCES = [
    ("ADS-B (adsb.fi)", "https://opendata.adsb.fi/api/v2/lat/41.0/lon/29.0/dist/5"),
    ("Satellites (CelesTrak)", "https://celestrak.org/NORAD/elements/gp.php?CATNR=25544&FORMAT=json"),
    ("Radiosondes (SondeHub)", "https://api.v2.sondehub.org/sondes?last=60"),
    ("Space weather (NOAA SWPC)", "https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json"),
]


def _doctor(port):
    """Check that this machine can run Signal Toys; prints one line per check."""
    import importlib
    import platform
    import socket

    from . import __version__, paths

    bad = 0

    def line(ok, label, detail=""):
        nonlocal bad
        bad += 0 if ok else 1
        print(f"  {'OK ' if ok else '!! '} {label}" + (f": {detail}" if detail else ""))

    print(f"Signal Toys {__version__} doctor")
    line(sys.version_info >= (3, 9), "Python", platform.python_version())
    for mod, pip_name in (("flask", "flask"), ("requests", "requests"), ("sgp4", "sgp4"), ("reportlab", "reportlab"),
                          ("websocket", "websocket-client"), ("socks", "PySocks"), ("cachetools", "cachetools"),
                          ("flask_limiter", "flask-limiter"), ("dotenv", "python-dotenv")):
        try:
            m = importlib.import_module(mod)
            line(True, pip_name, getattr(m, "__version__", "") or "installed")
        except ImportError:
            line(False, pip_name, f"missing (pip install {pip_name})")
    try:
        os.makedirs(paths.HOME, exist_ok=True)
        probe = os.path.join(paths.HOME, ".write-test")
        with open(probe, "w") as fh:
            fh.write("ok")
        os.remove(probe)
        line(True, "State folder", paths.HOME)
    except OSError as exc:
        line(False, "State folder", str(exc))
    if not os.path.isdir(paths.data_dir()):
        print(f"  --  Optional datasets: none in {paths.data_dir()} (camera and precinct layers use live OSM)")

    import requests
    ua = {"User-Agent": f"SignalToys/{__version__} doctor (+https://github.com/osintcommunity/signaltoys)"}
    from .endpoints import OVERPASS_ENDPOINTS as _OVERPASS_ENDPOINTS
    up = []
    for ep in _OVERPASS_ENDPOINTS:
        try:
            r = requests.post(ep, data={"data": "[out:json][timeout:10];node(1);out;"}, headers=ua, timeout=12)
            if r.status_code == 200 and r.text.lstrip().startswith("{"):
                up.append(ep.split("/")[2])
        except requests.RequestException:
            pass
    line(bool(up), "OpenStreetMap (Overpass)", f"{len(up)}/{len(_OVERPASS_ENDPOINTS)} mirrors answer" + (f" ({', '.join(up)})" if up else ""))
    for label, url in FREE_SOURCES:
        try:
            r = requests.get(url, headers=ua, timeout=12)
            line(r.status_code < 500, label, f"HTTP {r.status_code}" if r.status_code != 200 else "reachable")
        except requests.RequestException as exc:
            line(False, label, f"not reachable ({type(exc).__name__})")
    try:
        with socket.create_connection(("127.0.0.1", 9050), timeout=1.5):
            print("  --  Tor: running on 127.0.0.1:9050 (optional, Settings → Network)")
    except OSError:
        print("  --  Tor: not running (optional; Settings → Network can start it)")
    try:
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", port))
        line(True, "Port", f"{port} is free")
    except OSError:
        print(f"  --  Port {port} is in use: Signal Toys may already be running there; otherwise use --port 9090")
    print("Keys: add them in Settings. Every key is optional; the free sources above work without one.")
    print("Ready." if not bad else f"{bad} problem(s) found.")
    return 1 if bad else 0


def main(argv=None):
    from . import __version__
    p = argparse.ArgumentParser(prog="signaltoys", description="Signal Toys: local SIGINT / OSINT workbench")
    p.add_argument("command", nargs="?", choices=("serve", "doctor"), default="serve",
                   help="serve (default) starts the workbench; doctor checks this machine")
    p.add_argument("--host", help="bind address (default 127.0.0.1; anything else exposes the UI to your network)")
    p.add_argument("--port", type=int, help="port (default 8080)")
    p.add_argument("--home", help="state directory for keys, database and data (default ~/.signaltoys)")
    p.add_argument("--no-browser", action="store_true", help="do not open a browser tab")
    p.add_argument("--version", action="version", version=f"Signal Toys {__version__}")
    a = p.parse_args(argv)
    if a.home:
        os.environ["SIGNALTOYS_HOME"] = a.home
    if a.host:
        os.environ["SIGNALTOYS_HOST"] = a.host
    if a.port:
        os.environ["SIGNALTOYS_PORT"] = str(a.port)

    from . import paths
    if a.command == "doctor":
        sys.exit(_doctor(int(os.getenv("SIGNALTOYS_PORT", "8080"))))

    os.makedirs(paths.HOME, exist_ok=True)
    print(f"Signal Toys {__version__} · state: {paths.HOME}")
    if not os.path.isdir(paths.data_dir()):
        print(f"  optional datasets: put them in {paths.data_dir()} (camera / ALPR / precinct layers); without them OSM is used live")

    from .app_v2 import main as run
    if not a.no_browser and sys.stdout.isatty():
        import threading, webbrowser
        port = os.getenv("SIGNALTOYS_PORT", "8080")
        threading.Timer(2.5, lambda: webbrowser.open(f"http://localhost:{port}")).start()
    run()


if __name__ == "__main__":
    main()
