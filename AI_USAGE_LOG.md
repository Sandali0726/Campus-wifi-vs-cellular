# AI-Usage Log and Source Attribution

Required by CS4473 assignment §5. Every AI-generated or borrowed piece of code or text is listed here.
AI tools did **not** produce any measurement data; all data in `data/raw/` comes from our own phones.

## AI-usage log

| Date | Tool | Purpose | Files / functions affected | How the output was used / what we changed |
|---|---|---|---|---|
| 2026-11-21 | Claude Code (Anthropic) | Read the brief + proposal and produce an implementation plan and issue list | `.github/issue-drafts/*` | Plan reviewed by the group; issues adopted as the work breakdown |
| 2026-11-21 | Claude Code (Anthropic) | Repository skeleton | `README.md`, `.gitignore`, `AI_USAGE_LOG.md`, folder layout | Reviewed and approved by the group |
| 2026-11-21 | Claude Code (Anthropic) | Probe server + self-test (issue 2) | `server/probe_server.py`, `server/self_test.py`, `server/README.md` | Reviewed and approved by the group |
| 2026-11-21 | Claude Code (Anthropic) | Android app: project, UI, permissions (issue 3) | `android-app/` Gradle files, `AndroidManifest.xml`, `res/`, `MainActivity.kt`, `RunConfig.kt` | Reviewed by the group; validated on both phones in the trial and measurement walks |
| 2026-11-21 | Claude Code (Anthropic) | Foreground service, 10 s timer, skip logic (issue 4) | `MeasurementService.kt`, `MeasurementState.kt` | Reviewed by the group; validated on both phones in the trial and measurement walks |
| 2026-11-21 | Claude Code (Anthropic) | Wi-Fi / cellular / location readers (issue 5) | `WifiSignalReader.kt`, `CellSignalReader.kt`, `LocationTracker.kt` | Reviewed by the group; validated on both phones in the trial and measurement walks |
| 2026-11-21 | Claude Code (Anthropic) | HTTP probe + unit tests (issue 6) | `NetworkProbe.kt`, `ProbeMathTest.kt` | Reviewed by the group; validated on both phones in the trial and measurement walks |
| 2026-11-21 | Claude Code (Anthropic) | Network drop/switch events (issue 7) | `NetworkMonitor.kt` | Reviewed by the group; validated on both phones in the trial and measurement walks |
| 2026-11-21 | Claude Code (Anthropic) | CSV format, logger, data dictionary (issue 8) | `MeasurementRow.kt`, `CsvLogger.kt`, `MeasurementRowTest.kt`, `docs/DATA_DICTIONARY.md` | Reviewed by the group; validated on both phones in the trial and measurement walks |
| 2026-11-21 | Claude Code (Anthropic) | Analysis script and synthetic test-data generator (issue 9) | `analysis/analyse.py`, `analysis/make_test_data.py`, `analysis/README.md` | Synthetic data used only to test the code, never in results |
| 2026-11-21 | Claude Code (Anthropic) | Field protocol and templates (issue 10) | `docs/PROTOCOL.md`, `data/field-notes/*_template.md` | Reviewed by the group; route and walk details filled in from our own notes |
| 2026-11-21 | Claude Code (Anthropic) | Report skeleton and packaging script (issue 12) | `report/main.tex` (later removed), `report/README.md`, `report/make_package.sh` | LaTeX skeleton not used: the report was written in Google Docs |
| 2026-11-26 | Antigravity (Google DeepMind) | Audit codebase against assignment brief & proposal; fix 5 Android app edge-case bugs and add unit tests | `MeasurementService.kt`, `CsvLogger.kt`, `NetworkProbe.kt`, `NetworkMonitor.kt`, `MainActivity.kt`, `MeasurementRowTest.kt` | Made on branch `kaveesha/fix-measurement-bugs` and merged after the measurement walks; the walks of 27 Nov used the app without these changes |
| 2026-11-26 | Claude Code (Anthropic) | Checked the trial-walk CSVs and pointed out set-up errors (mobile data on the Wi-Fi phone, both phones set to A, location off) | none (advice only) | The group corrected the phone settings before the real walks |
| 2026-11-26 | Claude Code (Anthropic) | Fix for the Phone A/B row hidden under the title bar on Android 16 (#14) | `MainActivity.kt`, `AndroidManifest.xml`, `res/layout/activity_main.xml` | Reviewed by the group and tested on both Pixel 7 Pro phones |
| 2026-11-27 | Claude Code (Anthropic) | Checked every measurement CSV after each walk (roles, time slot, tap order, GPS, network leakage) | none (advice only) | All 12 files were accepted as recorded; nothing was edited |
| 2026-11-27 | Claude Code (Anthropic) | Analysis fix for reverse walks (P5 → P1), per-point success table, route-position time series, low-n flags (#15) | `analysis/analyse.py` | Reviewed by the group; outputs checked against the raw files |
| 2026-11-27 | Claude Code (Anthropic) | Demo presentation slides from the trial data (to be updated with final results) | Google Slides deck (not in the repository) | Reviewed and edited by the group |
| 2026-11-29 | Claude Code (Anthropic) | Walk logs pre-filled from the CSV events | `data/field-notes/walk_*_2026-11-27.md` | Weather, crowding, network and walkers added from our own notes |
| 2026-11-29 | Claude Code (Anthropic) | Final report text and tables filled from the analysis output, in the group's Google Doc | report (Google Doc, exported to PDF) | Reviewed and edited by the group; point descriptions, phones and contributions supplied by us |
| 2026-11-29 | Claude Code (Anthropic) | Viva preparation notes (likely questions, answers, evidence tables) in a separate tab of the Google Doc | Google Doc tab "Viva Q&A" (not submitted) | For our own preparation only |
| 2026-11-29 | Claude Code (Anthropic) | Final README, AI-usage log update, data package script | `README.md`, `AI_USAGE_LOG.md`, `report/README.md`, `report/make_package.py`, `analysis/README.md` | Reviewed by the group |

## Borrowed code / external sources

| File / function | Source (URL, docs, book) | What we changed |
|---|---|---|
| `server/README.md`, `analysis/analyse.py` (colours) | Reference categorical palette from the Claude Code dataviz guidance (blue `#2a78d6`, orange `#eb6834`) | Used as-is |
| `android-app/` | Android developer documentation (WifiInfo, TelephonyManager, TelephonyCallback, foreground services) | APIs used as documented |
| Report references [1], [2] | Sommers & Barford, IMC 2012; Huang et al., MobiSys 2012 | Cited in the Introduction for context only |
