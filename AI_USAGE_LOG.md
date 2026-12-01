# AI-Usage Log and Source Attribution

## Declaration

- **Tool:** Claude Code (Anthropic), the only AI tool used.
- **Scope:** code generation and refactoring (Android app, probe server, analysis script), debugging from logs and
  CSV files, checking the measurement files after each walk, and drafting documentation.
- **Not delegated to AI:** the physical experiment (choosing the route and points, carrying the phones on every walk,
  tapping the waypoints, taking the RSSI and analyser screenshots), acceptance of results, and the final review of
  every claim. All experimental data was produced by our own phones and probe server; none of it was generated,
  guessed or edited by AI. The synthetic data from `analysis/make_test_data.py` was used only to test the code.
- **Responsibility:** the authors are responsible for the content and correctness of everything submitted.

## AI-usage log

| Date | Purpose | Files / functions affected | How the output was used / what we changed |
|---|---|---|---|
| 2026&#8209;11&#8209;21 | Read the brief + proposal and produce an implementation plan and issue list | `.github/issue-drafts/*` | Used the issue list as our task list and divided the issues between the two of us. Verified: each issue checked against the brief and our proposal |
| 2026&#8209;11&#8209;21 | Repository skeleton | `README.md`, `.gitignore`, `AI_USAGE_LOG.md`, folder layout | Kept as the base layout of the repository; later we merged `report/` into `docs/`. Verified: layout checked against the submission rules in the brief |
| 2026&#8209;11&#8209;21 | Probe server + self-test (issue 2) | `server/probe_server.py`, `server/self_test.py`, `server/README.md` | Ran on the laptop during every walk to answer the pings and 256 kB downloads and to keep a request log. Code reviewed by the group and verified: `self_test.py` run before the walks; all 899 successful downloads of 27 Nov appear in the server log (validation sheet §2) |
| 2026&#8209;11&#8209;21 | Android app: project, UI, permissions (issue 3) | `android-app/` Gradle files, `AndroidManifest.xml`, `res/`, `MainActivity.kt`, `RunConfig.kt` | Installed on both Pixel 7 Pro phones; before each walk we set the phone, role, time slot and walk number on its start screen. Code reviewed by the group and verified: used in the trial walk (26 Nov) and the six walks of 27 Nov |
| 2026&#8209;11&#8209;21 | Foreground service, 10 s timer, skip logic (issue 4) | `MeasurementService.kt`, `MeasurementState.kt` | Kept both phones measuring every 10 s with the screen off while we walked. Code reviewed by the group and verified: probe times in the walk CSVs are 10 s apart, with SKIPPED rows when a probe was still running |
| 2026&#8209;11&#8209;21 | Wi-Fi / cellular / location readers (issue 5) | `WifiSignalReader.kt`, `CellSignalReader.kt`, `LocationTracker.kt` | Gave the Wi-Fi RSSI, cellular signal and GPS columns behind the signal results and route figures in the report. Code reviewed by the group and verified: app RSSI within 3 to 5 dB of the WiFiAnalyzer app on 1 Dec (validation sheet §1); GPS points checked on the route map |
| 2026&#8209;11&#8209;21 | HTTP probe + unit tests (issue 6) | `NetworkProbe.kt`, `ProbeMathTest.kt` | Produced the latency, download speed and success/failure values that the report compares. Code reviewed by the group and verified: download sizes and times in the CSVs matched the server log (validation sheet §2) |
| 2026&#8209;11&#8209;21 | Network drop/switch events (issue 7) | `NetworkMonitor.kt` | Logged the Wi-Fi drops and access point changes we used to explain the connection losses between P1 and P2. Code reviewed by the group and verified: NET_LOST, NET_AVAILABLE and access point change rows in the walk CSVs and the 1 Dec test run (validation sheet §3) |
| 2026&#8209;11&#8209;21 | CSV format, logger, data dictionary (issue 8) | `MeasurementRow.kt`, `CsvLogger.kt`, `MeasurementRowTest.kt`, `docs/DATA_DICTIONARY.md` | Gave one CSV file per phone per walk (12 files) that the analysis reads directly; the data dictionary is submitted with the data. Code reviewed by the group and verified: every column of the walk CSVs checked against the data dictionary |
| 2026&#8209;11&#8209;21 | Analysis script and synthetic test-data generator (issue 9) | `analysis/analyse.py`, `analysis/make_test_data.py`, `analysis/README.md` | Produced every table and figure in the report from the raw CSVs; the synthetic data was used only to test the script. Code reviewed by the group and verified: ran on synthetic data with known values; sample counts and medians checked against the raw CSVs |
| 2026&#8209;11&#8209;21 | Field protocol and templates (issue 10) | `docs/PROTOCOL.md`, `data/field-notes/*_template.md` | Followed on every walk for the route, points and timing; route and walk details filled in from our own notes. Verified: corrected where the real walks differed |
| 2026&#8209;11&#8209;26 | Audit codebase against assignment brief & proposal; fix 5 Android app edge-case bugs and add unit tests | `MeasurementService.kt`, `CsvLogger.kt`, `NetworkProbe.kt`, `NetworkMonitor.kt`, `MainActivity.kt`, `MeasurementRowTest.kt` | Fixed 5 edge-case bugs in the app and added tests; merged after the walks, so the data of 27 Nov was collected without these changes. Code reviewed by the group and verified: the changes were checked before merging |
| 2026&#8209;11&#8209;26 | Checked the trial-walk CSVs and pointed out set-up errors (mobile data on the Wi-Fi phone, both phones set to A, location off) | none (advice only) | Before the real walks we turned mobile data off on the Wi-Fi phone, set the second phone to B and turned location on. Verified: confirmed on the phones; the 27 Nov files show the right roles and GPS |
| 2026&#8209;11&#8209;26 | Fix for the Phone A/B row hidden under the title bar on Android 16 (#14) | `MainActivity.kt`, `AndroidManifest.xml`, `res/layout/activity_main.xml` | Made the Phone A/B choice visible on Android 16, so each phone was labelled correctly from 27 Nov. Code reviewed by the group and verified: installed on both phones; the Phone A/B row is visible |
| 2026&#8209;11&#8209;27 | Checked every measurement CSV after each walk (roles, time slot, tap order, GPS, network leakage) | none (advice only) | Told us after each walk whether the file was usable before moving on; all 12 files were kept as recorded and nothing was edited. Verified: compared with our own notes from each walk |

## Borrowed code / external sources

| File / function | Source (URL, docs, book) | What we changed |
|---|---|---|
| `server/README.md`, `analysis/analyse.py` (colours) | Reference categorical palette from the Claude Code dataviz guidance (blue `#2a78d6`, orange `#eb6834`) | Used as-is |
| `android-app/` | Android developer documentation (WifiInfo, TelephonyManager, TelephonyCallback, foreground services) | APIs used as documented |
| Report references [1], [2] | Sommers & Barford, IMC 2012; Huang et al., MobiSys 2012 | Cited in the Introduction for context only |
