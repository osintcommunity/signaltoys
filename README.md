<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="imgs/signaltoys-logo-light.png">
    <img src="imgs/signaltoys-logo.png" width="380" alt="Signal Toys">
  </picture>
</p>
<p align="center"><code>#OSINTforGood</code></p>

Signal Toys puts everything that transmits around a place on one map: Wi-Fi and
Bluetooth devices, cell towers, exposed and public cameras, aircraft,
satellites, ships and radio networks. It runs on your own machine. There is no
account and no cloud backend, and many sources work without any API key.

<p align="center"><img src="imgs/overview.png" alt="Signal Toys overview"></p>

## Install

You need Linux or macOS, Python 3.9+ and git.

```shell
git clone https://github.com/osintcommunity/signaltoys
cd signaltoys
./signaltoys doctor
```

The first run creates a `.venv` in the folder and installs the requirements.
`doctor` then checks the packages, the state folder and whether the free data
sources answer from your network.

Windows: double-click `start.bat`. Docker: `docker compose up -d`.

## Run

```shell
./signaltoys
```

The workbench opens at http://localhost:8080. Options: `--port 9090`,
`--home /path`, `--no-browser`.

## What it finds

| Area | Sources |
|---|---|
| **Air** | Live ADS-B traffic (adsb.fi), emergency squawks, military and drone filters, routes and registrations |
| **Space** | Satellite passes with their downlink frequencies (CelesTrak, SatNOGS) and space weather (NOAA) |
| **Radio** | LoRaWAN gateways, Meshtastic nodes, radiosondes with landing predictions, WSPR and PSKReporter HF paths, KiwiSDR receivers, APRS |
| **GNSS** | Jamming zones derived from ADS-B position quality |
| **Cameras** | 21 official public camera networks and OSM-mapped cameras; internet-exposed cameras with Shodan, FOFA, Censys, Netlas or ZoomEye keys |
| **Wireless and cellular** | Wi-Fi, Bluetooth and cell towers around a point (WiGLE, OpenCellID), with rogue AP, tracker and IMSI-catcher heuristics |
| **Sea** | AIS vessels (free aisstream.io key) |
| **Investigation** | Cases, change detection between scans, a correlation graph, timeline replay, area monitoring with webhook alerts, a watchlist, and PDF, KML, GeoJSON and CSV export |

<p align="center"><img src="imgs/adsb.png" alt="ADS-B"></p>

<p align="center"><img src="imgs/rf.png" alt="RF layers"></p>

### Also new in Signal Toys

- **`signaltoys doctor`.** Checks Python, the packages, the state folder, every
  free data source, Tor and the port.
- **OpenStreetMap that keeps working.** Live camera and map queries try four
  Overpass mirrors, skip one that is slow or returns an error page, and remember
  the one that answered.
- **KiwiSDR receivers again.** kiwisdr.com now hides its public list behind a
  captcha; Signal Toys reads the same list from its public mirror, so the SDR
  page shows hundreds of receivers.
- **Settings carry over.** After `pip install`, the first start imports keys,
  cases and scans from `~/.signalops` if you used SignalOps before.

## API keys

Every key is optional. Add the ones you have under **Settings**; they work as
soon as you save them. You can also put them in a `.env` file (see
`.env.example`).

<p align="center"><img src="imgs/settings.png" alt="Settings"></p>

- **State:** from a git checkout, keys, the database and data stay in the repo
  folder. With pip they live in `~/.signaltoys`.
- **Optional datasets:** camera, ALPR and precinct datasets go in `data/`.
- **Network:** optional Tor or a SOCKS proxy in Settings.

The web UI has no login, so keep it on localhost.

## Responsible use

Signal Toys is for lawful, authorised research and education. Finding a device
does not give you permission to access it. Follow local law and each
provider's terms.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE), [NOTICE](NOTICE) and
[CREDITS](CREDITS.md).

## Contributors

<p>
  <a href="https://github.com/emrekybs"><img src="https://github.com/emrekybs.png" width="64" alt="emrekybs"></a>
  <a href="https://github.com/dogucyber"><img src="https://github.com/dogucyber.png" width="64" alt="dogucyber"></a>
</p>

[@emrekybs](https://github.com/emrekybs) · [@dogucyber](https://github.com/dogucyber)

---

<p align="center">
  <b>Powered by OSINT Community</b><br>
  <code>#OSINTforGood</code><br><br>
  <img src="imgs/osint-community.jpg" width="220" alt="OSINT Community"><br><br>
  <a href="https://www.linkedin.com/company/osintcommunity">LinkedIn</a> ·
  <a href="https://osint.community/">osint.community</a>
</p>
