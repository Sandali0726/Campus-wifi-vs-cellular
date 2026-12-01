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
| 2026&#8209;11&#8209;21 | Read the brief + proposal and produce an implementation plan and issue list | `.github/issue-drafts/*` | Plan reviewed by the group; issues adopted as the work breakdown. Verified: checked each issue against the brief and our proposal |
| 2026&#8209;11&#8209;21 | Repository skeleton | `README.md`, `.gitignore`, `AI_USAGE_LOG.md`, folder layout | Reviewed and approved by the group. Verified: checked the layout against the submission rules in the brief |
| 2026&#8209;11&#8209;21 | Probe server + self-test (issue 2) | `server/probe_server.py`, `server/self_test.py`, `server/README.md` | Reviewed and approved by the group. Verified: ran `self_test.py`; all 899 successful downloads of 27 Nov appear in the server log (validation sheet §2) |
| 2026&#8209;11&#8209;21 | Android app: project, UI, permissions (issue 3) | `android-app/` Gradle files, `AndroidManifest.xml`, `res/`, `MainActivity.kt`, `RunConfig.kt` | Reviewed by the group; validated on both phones in the trial and measurement walks. Verified: built and installed on both Pixel 7 Pro phones; used in the trial walk (26 Nov) and the six walks of 27 Nov |
| 2026&#8209;11&#8209;21 | Foreground service, 10 s timer, skip logic (issue 4) | `MeasurementService.kt`, `MeasurementState.kt` | Reviewed by the group; validated on both phones in the trial and measurement walks. Verified: checked the probe times in the walk CSVs (one probe every 10 s, SKIPPED rows when a probe was still running) |
| 2026&#8209;11&#8209;21 | Wi-Fi / cellular / location readers (issue 5) | `WifiSignalReader.kt`, `CellSignalReader.kt`, `LocationTracker.kt` | Reviewed by the group; validated on both phones in the trial and measurement walks. Verified: app Wi-Fi RSSI compared with the WiFiAnalyzer app on 1 Dec: within 3 to 5 dB (validation sheet §1); GPS points checked on the route map |
| 2026&#8209;11&#8209;21 | HTTP probe + unit tests (issue 6) | `NetworkProbe.kt`, `ProbeMathTest.kt` | Reviewed by the group; validated on both phones in the trial and measurement walks. Verified: download sizes and times in the CSVs matched the server log (validation sheet §2) |
| 2026&#8209;11&#8209;21 | Network drop/switch events (issue 7) | `NetworkMonitor.kt` | Reviewed by the group; validated on both phones in the trial and measurement walks. Verified: nET_LOST, NET_AVAILABLE and access point change rows seen in the walk CSVs and the 1 Dec test run (validation sheet §3) |
| 2026&#8209;11&#8209;21 | CSV format, logger, data dictionary (issue 8) | `MeasurementRow.kt`, `CsvLogger.kt`, `MeasurementRowTest.kt`, `docs/DATA_DICTIONARY.md` | Reviewed by the group; validated on both phones in the trial and measurement walks. Verified: opened the walk CSVs and checked every column against the data dictionary |
| 2026&#8209;11&#8209;21 | Analysis script and synthetic test-data generator (issue 9) | `analysis/analyse.py`, `analysis/make_test_data.py`, `analysis/README.md` | Synthetic data used only to test the code, never in results. Verified: ran on synthetic data with known values; checked sample counts and medians against the raw CSVs |
| 2026&#8209;11&#8209;21 | Field protocol and templates (issue 10) | `docs/PROTOCOL.md`, `data/field-notes/*_template.md` | Reviewed by the group; route and walk details filled in from our own notes. Verified: followed on the walks; corrected where the real walks differed |
| 2026&#8209;11&#8209;26 | Audit codebase against assignment brief & proposal; fix 5 Android app edge-case bugs and add unit tests | `MeasurementService.kt`, `CsvLogger.kt`, `NetworkProbe.kt`, `NetworkMonitor.kt`, `MainActivity.kt`, `MeasurementRowTest.kt` | Fix the issues. Verified: reviewed the changes before merging |
| 2026&#8209;11&#8209;26 | Checked the trial-walk CSVs and pointed out set-up errors (mobile data on the Wi-Fi phone, both phones set to A, location off) | none (advice only) | The group corrected the phone settings before the real walks. Verified: confirmed on the phones themselves; the 27 Nov files show the right roles and GPS |
| 2026&#8209;11&#8209;26 | Fix for the Phone A/B row hidden under the title bar on Android 16 (#14) | `MainActivity.kt`, `AndroidManifest.xml`, `res/layout/activity_main.xml` | Reviewed by the group and tested on both Pixel 7 Pro phones. Verified: installed on both phones; the Phone A/B row is visible |
| 2026&#8209;11&#8209;27 | Checked every measurement CSV after each walk (roles, time slot, tap order, GPS, network leakage) | none (advice only) | All 12 files were accepted as recorded; nothing was edited. Verified: compared with our own notes from each walk |

## Borrowed code / external sources

| File / function | Source (URL, docs, book) | What we changed |
|---|---|---|
| `server/README.md`, `analysis/analyse.py` (colours) | Reference categorical palette from the Claude Code dataviz guidance (blue `#2a78d6`, orange `#eb6834`) | Used as-is |
| `android-app/` | Android developer documentation (WifiInfo, TelephonyManager, TelephonyCallback, foreground services) | APIs used as documented |
| Report references [1], [2] | Sommers & Barford, IMC 2012; Huang et al., MobiSys 2012 | Cited in the Introduction for context only |
