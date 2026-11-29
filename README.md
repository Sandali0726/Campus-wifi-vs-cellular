# Measuring Wi-Fi and Cellular Performance Along a University Route

CS4473 Mobile Computing — Group Research Project (Assignment 2), **Option F: Mobile Network Measurement**
Group 11: K.K.S. Kapuruge (220301V), W.S.S. Jayawardhana (220282K)

**Research question:** How do signal strength, latency and download speed change along a campus route
(GTN Lab → Library, points P1–P5), how do Wi-Fi and cellular compare, and does this differ between an
off-peak (08:00–09:00) and a peak (12:30–13:30) time of day?

Two identical Google Pixel 7 Pro phones (Android 16) were walked together: one with only Wi-Fi active
(University of Moratuwa campus Wi-Fi), one with only cellular (Mobitel, LTE) active. A Kotlin app on each
phone logs one CSV row every 10 s and on every waypoint tap (signal, network type, latency as the median
of 3 pings, download speed of a 256 000-byte file, GPS position, waypoint, network events).

## Results in brief

Six walks on 27 November 2026 (three off-peak, three peak), twelve CSV files, 1 140 probes.

- **Where Wi-Fi worked it was faster:** at P1, P2 and P5 its median latency was 91–131 ms against
  162–197 ms for cellular, and its download speed 5.6–7.4 Mbps against 2.8–3.7 Mbps.
- **Cellular was far more reliable:** 552 of 555 cellular probes succeeded (99.5%) against 347 of 531
  Wi-Fi probes (65%).
- **Wi-Fi gap outside the Medical Center (P3):** only 3 of 27 Wi-Fi probes succeeded there; the phones
  connected to four distant access points at a median RSSI of −88 dBm.
- **Peak hour affected Wi-Fi only:** mean Wi-Fi latency rose from 102 to 126 ms and varied much more
  between walks; cellular latency did not change (187 and 186 ms).
- **Handset check:** each network gave similar results on phone A and phone B (the phones swapped roles).

Full tables and figures: run the analysis (below) and open `analysis/output/summary.md`.

## Repository layout

| Folder | Contents |
|---|---|
| [`android-app/`](android-app/) | Kotlin Android app (the measurement instrument) |
| [`server/`](server/) | Laptop probe server reached through a fixed ngrok URL |
| [`data/raw/`](data/raw/) | Raw CSVs pulled from the phones — never edited by hand |
| [`data/field-notes/`](data/field-notes/) | Walk logs for the six walks, and the templates |
| [`analysis/`](analysis/) | `analyse.py` — rebuilds every table and figure from `data/raw/` |
| [`docs/`](docs/) | [Field protocol](docs/PROTOCOL.md) and [CSV data dictionary](docs/DATA_DICTIONARY.md) |
| [`report/`](report/) | Report figures, the report PDF and `make_package.py` (builds the data package ZIP) |
| [`AI_USAGE_LOG.md`](AI_USAGE_LOG.md) | AI tools used, for what, and how the output was used |

## How to reproduce

1. **Server** — see [`server/README.md`](server/README.md) (start server, start ngrok on the static domain).
2. **App** — open `android-app/` in Android Studio, build and install on both phones, enter the ngrok URL.
3. **Walks** — follow [`docs/PROTOCOL.md`](docs/PROTOCOL.md); copy CSVs into `data/raw/`.
4. **Analysis** — `pip install -r analysis/requirements.txt && python analysis/analyse.py`
   → tables and figures in `analysis/output/`.
5. **Data package** — `python report/make_package.py` → `CS4473_Group11_data_package.zip`.

## Status

| Part | State |
|---|---|
| Probe server | done; used for all walks |
| Android app | done; validated on both Pixel 7 Pro phones |
| Data collection | done: 6 walks, 12 CSV files in `data/raw/` (27 Nov 2026) |
| Analysis | done; outputs rebuilt from the real data |
| Report | written in Google Docs, submitted as PDF; figures in `report/figures/` |

## Project tracking

Work was split into GitHub issues; their drafts are in [`.github/issue-drafts/`](.github/issue-drafts/).
AI use is recorded in [`AI_USAGE_LOG.md`](AI_USAGE_LOG.md).
