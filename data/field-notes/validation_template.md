# Validation sheet (ground truth checks)

Date: sections 2–3 from the walks of 27 Nov 2026; section 1 checked on ____
Phones: A = Pixel 7 Pro (Android 16), B = Pixel 7 Pro (Android 16)

## 1. Wi-Fi RSSI: app vs Android settings

| Spot | Time | App RSSI (dBm) | Settings RSSI (dBm) | Difference |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

## 2. Download: phone CSV vs server log

Five successful downloads from phone B, off-peak walk 1 (`B_CELL_OFFPEAK_walk1_20261127-080513.csv`).
All 899 successful downloads in the 12 CSV files have `dl_bytes` = 256000.

| Probe time (CSV) | dl_bytes (CSV) | dl_total_ms (CSV) | bytes_sent (server) | server time | Match? |
|---|---|---|---|---|---|
| 08:05:13.805 | 256000 | 988 | | | |
| 08:05:23.813 | 256000 | 896 | | | |
| 08:05:33.817 | 256000 | 983 | | | |
| 08:05:43.851 | 256000 | 542 | | | |
| 08:05:53.828 | 256000 | 716 | | | |

## 3. Network events

| Action | Expected row | Seen in CSV? |
|---|---|---|
| Wi-Fi off | EVENT NET_LOST | Yes: natural drop during the walk, phone A, off-peak walk 1, 08:06:39 (32 NET_LOST rows in the 12 files) |
| Wi-Fi on | EVENT NET_AVAILABLE | Yes: the same connection came back at 08:06:59 (50 NET_AVAILABLE rows in the 12 files) |
| Wrong role (data on while in Wi-Fi role) | ⚠ warning on screen | |
