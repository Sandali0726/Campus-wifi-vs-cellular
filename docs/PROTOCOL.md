# Field protocol

Follow this on **every** walk so that the conditions stay constant (proposal §3).

## Route and points

Route: **GTN Lab → Library**, University of Moratuwa, about **540 m**, with indoor and outdoor stretches.
Mark each point physically (tape on the floor or a fixed landmark) and photograph it once for the report.

| Point | Description | Indoor / outdoor |
|---|---|---|
| P1 | GTN Lab | indoor |
| P2 | Maths Department | indoor |
| P3 | Medical Centre | outdoor |
| P4 | Old Gym | outdoor |
| P5 | Library | indoor |

## Schedule (2 factors × 2 levels, 3 repetitions)

| Slot | Time | Walks |
|---|---|---|
| Off-peak | 08:00–09:00 | 3 |
| Peak | 12:30–13:30 | 3 |

All six walks were done on **27 Nov 2026** (sunny; crowding low off-peak, very high at peak).
Walks 1 and 3 go **P1 → P5**; walk 2 goes **P5 → P1**, so that no point is always measured first.

**Role swap** (cancels handset differences; the twist in the proposal):

| Walk | Off-peak: Phone A | Off-peak: Phone B | Peak: Phone A | Peak: Phone B |
|---|---|---|---|---|
| 1 | Wi-Fi | Cellular | **Cellular** | **Wi-Fi** |
| 2 | **Cellular** | **Wi-Fi** | Wi-Fi | Cellular |
| 3 | Wi-Fi | Cellular | **Cellular** | **Wi-Fi** |

The peak slot uses the opposite pattern to off-peak, so over the 6 walks each phone measures each
network exactly three times. Phone A was carried by K.K.S. Kapuruge and phone B by W.S.S. Jayawardhana.

## Before the walk (checklist, both phones)

- [ ] Laptop: `probe_server.py` and ngrok running; `python server/self_test.py <ngrok URL>` passes
- [ ] Date & time set to **automatic**, on both phones (clock sync)
- [ ] Wi-Fi-role phone: **Wi-Fi ON, mobile data OFF**, connected to the campus network (University of Moratuwa campus Wi-Fi)
- [ ] Cellular-role phone: **Wi-Fi OFF, mobile data ON** (Mobitel)
- [ ] Battery saver OFF, battery above 50 %, all other apps closed, screen timeout long (the app keeps the screen on)
- [ ] Location ON; Bluetooth state the same as on the other walks
- [ ] In the app: phone, role, time slot, walk number and URL are correct
- [ ] Walk log started (`data/field-notes/walk_log_template.md`)

## During the walk

1. Press **Start** on both phones at P1. Hold both phones at chest height, side by side, screens on.
2. At each point: tap **Pk on both phones at the same moment**, stand still for **40 s**
   (the app shows "✔ walk on"), then walk on at normal pace.
3. Write down any place where a phone showed no signal, a "No internet" icon, or switched network.
4. At P5, after 40 s, press **Stop** on both phones.

## After the walk

- [ ] Copy the CSVs from both phones (Share button, or `adb pull`) into `data/raw/` **without editing them**
- [ ] Copy the day's `server/logs/server_log_<date>.csv` to `data/field-notes/`
- [ ] Finish the walk log; commit both

## Validation

Fill in a copy of `data/field-notes/validation_template.md`. Done for this study in
[`data/field-notes/validation_2026-12-01.md`](../data/field-notes/validation_2026-12-01.md):
1. At 3 spots, compare the RSSI on the app screen with the RSSI shown by a Wi-Fi analyser app on the same phone
   (we used WiFiAnalyzer on 1 Dec 2026; Pixel settings show no dBm value).
2. For 5 downloads, compare `dl_bytes` and `dl_total_ms` in the CSV with the server log
   (bytes_sent must be 256000; the timestamps must line up).
3. Turn Wi-Fi off and on during a test run, and check that `NET_LOST` / `NET_AVAILABLE` rows appear.
