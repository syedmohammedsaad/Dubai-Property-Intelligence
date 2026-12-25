# Dubai Property Intelligence
### DLD transaction analytics | A property-market research workbench

An analyst-facing product for exploring Dubai real-estate transactions using official Dubai Land Department (DLD) open-data releases.

> **Data integrity:** Upload a genuine CSV/XLSX export from the official Data.Dubai / Dubai Pulse / DLD catalogue. No fabricated properties, transaction prices, rents or yields are bundled.

## Capabilities
- Transaction counts and total disclosed transaction value.
- Median transaction value.
- Median value per source area unit when transaction amount and area are present. The app does not assume square feet versus square metres; verify the source unit.
- Area/community and property-type comparisons when those fields are included.
- Time trends, value distribution and CSV export.
- Data-quality panel for source coverage and parsed records.

## Data source
- Publisher: Dubai Land Department (DLD).
- [Official Dubai open-data platform](https://data.dubai/)
- [Dubai Pulse DLD transactions catalogue](https://www.dubaipulse.gov.ae/data/dld-transactions)
- Some datasets may require an access request. Follow the dataset licence and attribution requirements.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Expected input
CSV or XLSX from the official DLD transactions dataset. Map the transaction date and amount columns. Area, community and property type are optional. Confirm the unit and semantics of every mapped field against the source metadata before using the metrics.

## Dashboard preview
![Dubai Property Intelligence interface preview](assets/dashboard-preview.svg)

> Illustrative interface preview only; not a screenshot of a running app.

## Deployment
- Entrypoint: `app.py` · Branch: `main` · Dependencies: `requirements.txt`.
- [Deploy with Streamlit Community Cloud](https://share.streamlit.io/).
- Intended URL: `https://dubai-property-intelligence.streamlit.app` (only valid if available and assigned during deployment).

## Interpretation limits
Registered transaction values are not asking prices or guaranteed valuations. Rental yield cannot be calculated from sales records alone. The app does not infer missing rents or market values.

## Stack
Python · Streamlit · Pandas · Plotly · OpenPyXL
