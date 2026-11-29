# Walk log: OFFPEAK walk 1, 27 Nov 2026

> Times, roles and events taken from the two CSV files of this walk; conditions and walkers from the walkers' notes.

| Field | Value |
|---|---|
| Date | 2026-11-27 |
| Time slot | OFFPEAK |
| Walk number | 1 |
| Direction | P1 → P5 |
| Start time (first tap, P1) | 08:05:15 |
| End time (last tap P5 / stop) | 08:19:53 / 08:20:34 |
| Phone A role | WIFI |
| Phone B role | CELL |
| Wi-Fi SSID | University of Moratuwa campus Wi-Fi |
| Weather | Sunny |
| Crowding (low / medium / high) | Low (few people around) |
| Laptop network | University of Moratuwa campus Wi-Fi (probe server + ngrok) |
| Walkers | Phone A: K.K.S. Kapuruge (Kaveesha Kapuruge); Phone B: W.S.S. Jayawardhana (Sandali Jayawardhana) |
| Raw files | `A_WIFI_OFFPEAK_walk1_20261127-080515.csv`, `B_CELL_OFFPEAK_walk1_20261127-080513.csv` |

## Observations (from the logged events)

| Time | Location (point / segment) | Phone | What happened |
|---|---|---|---|
| 08:06:39 | P1→P2 | A | Wi-Fi connection lost for 20 s (NET_LOST → NET_AVAILABLE) |
| 08:07:34 | P1→P2 | A | Wi-Fi connection lost for 6 s (NET_LOST → NET_AVAILABLE) |
| 08:08:57 | P1→P2 | A | Wi-Fi connection lost for 37 s (NET_LOST → NET_AVAILABLE) |
| 08:12:24 | P2→P3 | A | Wi-Fi connection lost for 4 s (NET_LOST → NET_AVAILABLE) |
| 08:12:48 | P2→P3 | A | Wi-Fi connection lost for 0 s (NET_LOST → NET_AVAILABLE) |
| 08:14:02 | P2→P3 | A | Wi-Fi connection lost for 1 s (NET_LOST → NET_AVAILABLE) |
| 08:17:32 | P4 | A | Wi-Fi connection lost for 1 s (NET_LOST → NET_AVAILABLE) |
| 08:18:47 | P4→P5 | A | Wi-Fi connection lost, not back before stop |
| whole walk | - | A | Wi-Fi: 34 OK / 57 failed / 6 skipped probes |
| whole walk | - | B | Cellular: 94 OK / 0 failed / 3 skipped probes |

## Deviations from protocol

- Phone A (Wi-Fi) joined an access point at about 08:12 after which HTTPS to the server was intercepted (`SSLPeerUnverifiedException`, 31 probes) - most likely a login/captive-portal network. Counted as *connected but unusable*.
