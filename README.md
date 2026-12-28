# Dubai Property Intelligence
### DLD transaction analytics | A property-market research workbench

An analyst-facing Streamlit application for exploring Dubai real-estate transactions from official Dubai Land Department (DLD) open-data exports.

> **Bundled data:** The dashboard opens with aggregate summaries derived from the genuine DLD transactions CSV downloaded on 28 December 2026. The supplied file contains 213,792 source rows covering 1 January–28 December 2026. Historical 2024–2025 records were not accessible during setup, so the dashboard is explicitly labelled 2026-only. No fabricated property data is bundled.

## Live deployment
[Open Dubai Property Intelligence](https://dubai-property-intelligence-jwjwoeml5jjnsuhqxebekt.streamlit.app/)

## Capabilities
- Tap-to-select monthly measures (no searchable dropdown or keyboard input).
- Monthly source-record activity and distinct transaction-reference counts.
- Community activity benchmarks and property-type mix.
- Source-row value summaries, clearly labelled to avoid implying deduplicated transaction totals.
- Optional upload of the full DLD CSV/XLSX for filtered record-level exploration.
- Downloadable source-derived summary tables and coverage notes.

## Official data source and access
- Publisher: Dubai Land Department (DLD).
- [Dubai Land Department open data](https://dubailand.gov.ae/en/open-data/real-estate-data/)
- [Dubai Pulse DLD transactions catalogue](https://www.dubaipulse.gov.ae/data/dld-transactions)
- [Data.Dubai](https://data.dubai/)
- Some catalogue pages or downloads may be restricted by the portal, account permissions, network policy or access controls. If the browser rejects a request, use an accessible official DLD/Dubai Pulse export and follow its licence and attribution requirements.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Input workflow
Upload a genuine CSV or XLSX export from the DLD transactions dataset. Map the transaction date and amount columns. Area, community and property type are optional. Confirm the unit and semantics of each mapped field against the source metadata before interpreting metrics. The application does not infer missing values or substitute demo transactions.

## Deployment
- Entrypoint: `app.py` · Branch: `main` · Dependencies: `requirements.txt`.
- [Streamlit Community Cloud](https://share.streamlit.io/).

## Data visualisation preview

![Dubai-Property-Intelligence source-data visualisation](assets/dashboard-preview.svg)

> Static chart preview generated from the bundled repository CSV data. Open the live Streamlit dashboard above for the interactive version.

## Interpretation limits
Registered transaction values are not asking prices or guaranteed valuations. Rental yield cannot be calculated from sales records alone. Price per area is meaningful only when the source area unit is confirmed. This dashboard is not a property valuation service.

## Stack
Python · Streamlit · Pandas · Plotly · OpenPyXL
