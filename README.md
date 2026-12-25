# Dubai Property Intelligence
### DLD transaction analytics | A property-market research workbench

An analyst-facing product for exploring Dubai real-estate transactions using official Dubai Land Department (DLD) open-data releases. The app accepts the official DLD transaction export and transforms it into transparent market indicators.

> **Data integrity:** No fabricated properties, transaction prices, rents or yields are bundled. Use the real CSV/XLSX file downloaded from the official Data.Dubai / Dubai Pulse / DLD open-data portal. The interface validates columns and refuses to calculate a metric when its required fields are absent.

## Capabilities
- Transaction volume and total disclosed transaction value.
- Median price per square foot / square metre when area and amount are present.
- Area, property type, transaction type and time-period comparisons.
- Price distribution and trend charts.
- CSV export of filtered official records.
- Data-quality panel showing date coverage, missing values and row counts.

## Data source
- Publisher: Dubai Land Department (DLD).
- Official Dubai open-data platform: https://data.dubai/
- Dubai Pulse dataset catalogue: https://www.dubaipulse.gov.ae/data/dld-transactions
- Data.Dubai provides open datasets and official statistics; some shared datasets require an access request. Download the publicly available DLD transactions extract and upload it in the app.
- Attribution: Dubai Land Department / Dubai Pulse. Respect the dataset's licence and terms.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Expected input
CSV or XLSX exported from the official DLD transactions dataset. DLD field names may change across releases. The app includes a column-mapping screen for common variants rather than silently assuming a schema. Required concepts: transaction date and transaction amount. Area and property type are optional for the corresponding analysis.

## Interpretation
Transaction prices are observed registered transaction values, not asking prices or guaranteed valuations. A transaction-based yield cannot be calculated from sales data alone; rental yield is shown only if the user supplies a separate real DLD rental dataset and maps its rent field. The project will not infer missing rents.

## Dashboard preview

![DUBAI PROPERTY INTELLIGENCE interface preview](assets/dashboard-preview.svg)

> This is an illustrative interface preview, not a screenshot of a running deployment. Charts and metrics populate only after the app connects to or receives the official source data.

## Deployment

- **Target Streamlit URL:** [https://dubai-property-intelligence.streamlit.app](https://dubai-property-intelligence.streamlit.app) — reserved as the intended public URL; it is **not live until Community Cloud deployment is completed**.
- **Deploy from GitHub:** [Open Streamlit Community Cloud](https://share.streamlit.io/).
- Entrypoint: `app.py` · Branch: `main` · Dependencies: `requirements.txt`.
- Step-by-step instructions: [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md).

## Stack
Python · Streamlit · Pandas · Plotly · OpenPyXL

## Portfolio value
Demonstrates requirements thinking, data ingestion, data validation, KPI design, market segmentation, exploratory analytics, and clear communication of data limitations.
