# Dubai Property Intelligence
### DLD transaction analytics | A property-market research workbench

An analyst-facing Streamlit application for exploring Dubai real-estate transactions from official Dubai Land Department (DLD) open-data exports.

> **Current data-access status:** The Data.Dubai page tested during setup returned an access-rejection message in the user's browser. This is a portal-side access restriction; it is not evidence that a DLD dataset was successfully downloaded. The app therefore relies on a genuine CSV/XLSX export supplied by the analyst. No fabricated properties, transaction prices, rents or yields are bundled.

## Live deployment
[Open Dubai Property Intelligence](https://dubai-property-intelligence-jwjwoeml5jjnsuhqxebekt.streamlit.app/)

## Capabilities
- Transaction counts and total disclosed transaction value, when those fields are present.
- Median transaction value.
- Median value per source area unit when amount and area fields are available.
- Area/community and property-type comparisons when included in the uploaded source.
- Time trends, value distribution and CSV export.
- Data-quality checks for source coverage and parsed records.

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

## Dashboard preview
![Dubai Property Intelligence interface preview](assets/dashboard-preview.svg)

> This is an illustrative interface preview, not a screenshot of the deployed application. The Data.Dubai access-denial screen supplied during testing is a source-portal diagnostic, not an app screenshot.

## Interpretation limits
Registered transaction values are not asking prices or guaranteed valuations. Rental yield cannot be calculated from sales records alone. Price per area is meaningful only when the source area unit is confirmed. This dashboard is not a property valuation service.

## Stack
Python · Streamlit · Pandas · Plotly · OpenPyXL
