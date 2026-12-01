# Validation sheet (ground truth checks)

Date: section 1 checked on **1 Dec 2026** (13:10–13:21, peak slot); sections 2–3 use the walks of **27 Nov 2026**.
Phones: A = Pixel 7 Pro (Android 16), B = Pixel 7 Pro (Android 16).
Evidence: [`validation_2026-12-01/`](validation_2026-12-01/) (screenshots, the 1 Dec test-run CSV and the server log of 27 Nov).

## 1. Wi-Fi RSSI: app vs Wi-Fi analyser

Phone A in the Wi-Fi role ran a test walk (walk number 8, so it cannot be mixed up with the real walks 1–3):
`A_WIFI_PEAK_walk8_20261201-131057.csv`. At each spot we took a screenshot of NetMeasure and straight after it a
screenshot of **WiFiAnalyzer (open-source, VREM Software)** on the same phone, reading the network marked
"Current connection". The app's on-screen value is the last CSV row (its "Rows" counter), so each screenshot is
matched to its row and time. Rows after the P3 readings (from row 94) belong to the walk back and are not used.

| Spot | CSV row | Time (CSV) | App RSSI (dBm) | Analyser RSSI (dBm) | Difference | Screenshots |
|---|---|---|---|---|---|---|
| P1 GTN Lab | 5 | 13:10:57.5 | −69 | −64 | 5 | `P1_app_1`, `P1_analyser_1` |
| P1 GTN Lab | 6 | 13:11:07.5 | −66 | −63 | 3 | `P1_app_2`, `P1_analyser_2` |
| P1 GTN Lab | 7 | 13:11:17.6 | −67 | −63 | 4 | `P1_app_3`, `P1_analyser_3` |
| P2 Maths Dept | 59–62 | 13:17:17–13:17:37 | no Wi-Fi (`net=OTHER`) | no current connection | not comparable | `P2_app_*`, `P2_analyser_*` |
| P3 Medical Centre | 91–93 | 13:20:57–13:21:27 | −84, then no Wi-Fi | no current connection | not comparable | `P3_app_*`, `P3_analyser_*` |

**Result.** At P1 the app agreed with the analyser within **3 to 5 dB** in all three readings (mean −67.3 against
−63.3 dBm), on the same access point. The app reads slightly lower: it reports Android's connection RSSI
(`WifiInfo`), while the analyser shows the RSSI of its last scan, and the two are taken a few seconds apart.
A constant offset of this size does not change the comparison between points.

**P2 and P3.** The Wi-Fi connection dropped, as on the walks, so there was no connected value to compare:

- Between P1 and P2 the phone changed access point 10 times in about 4 minutes (−72 to −89 dBm) and lost Wi-Fi
  three times; after 13:15:42 it did not come back before P2 (13:17:17).
- Arriving at P3 the phone was on access point `cb547f6e` at −84 to −86 dBm, then lost Wi-Fi at 13:20:58.
  `cb547f6e` is one of the four access points phone A used at P3 on peak walk 2 on 27 Nov (−88 to −90 dBm).
- At P3 the analyser heard campus networks (UoM_Wireless / eduroam, `00:38:df:23:1e:*`) only at −87 to −91 dBm,
  estimated 100 to 350 m away (`P3_analyser_2`, `P3_analyser_3`), matching the walk median of −88 dBm.
  `P3_analyser_1` still shows a scan from the approach to P3 (the access point it lists disappears 15 s later).

The analyser also shows that UoM_Wireless and eduroam come from the same access points (BSSIDs differing only in the
last digit, for example `f4:7f:35:76:d7:30` and `…:31` at P1), as stated on the CITeS coverage-area page.

## 2. Download: phone CSV vs server log

Server log: [`validation_2026-12-01/server_log_20261127.csv`](validation_2026-12-01/server_log_20261127.csv)
(the `client` column with the phones' IP addresses is removed).

**All 899 successful downloads in the 12 CSV files match a `/file` request in the server log with
`bytes_sent` = 256000 and status 200.** The server logged 945 downloads: the other 46 are a test burst before the
walks (16) and downloads the server finished sending but the phone gave up on (30, timeouts on weak Wi-Fi).

The laptop clock was wrong that day: server times are **74 min ahead** in the off-peak slot and **25 min ahead** in
the peak slot. The phones use automatic network time, so their times are correct. The offset is constant within
each slot, and after removing it every download lines up within seconds. Five examples from phone B, off-peak
walk 1 (`B_CELL_OFFPEAK_walk1_20261127-080513.csv`), server times corrected by −74 min:

| Probe time (CSV) | dl_bytes (CSV) | dl_total_ms (CSV) | bytes_sent (server) | Server time (corrected) | Match? |
|---|---|---|---|---|---|
| 08:05:13.805 | 256000 | 988 | 256000 | 08:05:15.625 | Yes |
| 08:05:23.813 | 256000 | 896 | 256000 | 08:05:25.267 | Yes |
| 08:05:33.817 | 256000 | 983 | 256000 | 08:05:35.238 | Yes |
| 08:05:43.851 | 256000 | 542 | 256000 | 08:05:45.303 | Yes |
| 08:05:53.828 | 256000 | 716 | 256000 | 08:05:55.248 | Yes |

The server request comes about 2 s after the probe time because the probe first sends its three pings.

## 3. Network events

| Action | Expected row | Seen in CSV? |
|---|---|---|
| Wi-Fi off | EVENT NET_LOST | Yes: natural drop during the walk, phone A, off-peak walk 1, 08:06:39 (32 NET_LOST rows in the 12 files) |
| Wi-Fi on | EVENT NET_AVAILABLE | Yes: the same connection came back at 08:06:59 (50 NET_AVAILABLE rows in the 12 files) |
| Wi-Fi lost while walking | EVENT TRANSPORT_CHANGE / AP change | Yes: 1 Dec test run, rows 12–87 (for example `WIFI->OTHER` at 13:15:42) |
| Wrong role (data on while in Wi-Fi role) | ⚠ warning on screen | Not tested on 1 Dec |
