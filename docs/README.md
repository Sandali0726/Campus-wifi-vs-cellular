# Docs

`PROTOCOL.md` is the field protocol and `DATA_DICTIONARY.md` explains every CSV column.

## Report

The report was written in Google Docs (two-column layout, 3–4 pages, sections as required by the
assignment §5) and is submitted as a PDF. Save the final PDF here as
`CS4473_Group11_report.pdf` before running the packaging script, so the data package contains it.

`figures/` holds the three figures used in the report:

| File | Figure in the report | Made by |
|---|---|---|
| `fig1_block_diagram.png` | Fig. 1, components of NetMeasure and the probe path | drawn for the proposal |
| `fig_route_dl_mbps.png` | Fig. 2, download speed at P1–P5 per network and time slot | `analysis/analyse.py` |
| `fig_scatter.png` | Fig. 3, signal strength against latency and speed | `analysis/analyse.py` |

Every number in the report comes from `analysis/output/summary.md`, produced by
`python analysis/analyse.py` from the twelve CSV files in `data/raw/`.

## Data package

```bash
python analysis/analyse.py        # rebuilds analysis/output/ from data/raw/
python docs/make_package.py       # writes CS4473_Group11_data_package.zip in the repository root
```
