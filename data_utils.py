import io
import pandas as pd

DATE_CANDIDATES = ["transaction date", "date", "registration date", "instance date", "procedure date"]
AMOUNT_CANDIDATES = ["amount", "transaction amount", "actual worth", "contract amount"]
AREA_CANDIDATES = ["transaction size (sq.m)", "transaction size", "property size (sq.m)", "property size", "area size"]
COMMUNITY_CANDIDATES = ["area", "community", "master project", "project"]
TYPE_CANDIDATES = ["property type", "property sub type", "property usage", "usage"]

def read_property_file(uploaded_file):
    name = uploaded_file.name.lower()
    if name.endswith(".csv"):
        frame = pd.read_csv(uploaded_file)
    elif name.endswith((".xlsx", ".xls")):
        frame = pd.read_excel(uploaded_file)
    else:
        raise ValueError("Upload a CSV or Excel export from Dubai Land Department.")
    if frame.empty:
        raise ValueError("The uploaded source file contains no rows.")
    frame.columns = [str(c).strip() for c in frame.columns]
    return frame

def find_column(columns, candidates):
    normalized = {str(c).strip().lower(): c for c in columns}
    for candidate in candidates:
        if candidate in normalized:
            return normalized[candidate]
    return None

def parse_amount(series):
    cleaned = series.astype(str).str.replace(",", "", regex=False).str.replace("AED", "", case=False, regex=False).str.strip()
    return pd.to_numeric(cleaned, errors="coerce")

def prepare_transactions(raw, date_col, amount_col, area_col=None, community_col=None, type_col=None):
    if date_col not in raw or amount_col not in raw:
        raise ValueError("Choose valid transaction date and amount columns.")
    frame = raw.copy()
    frame["transaction_date"] = pd.to_datetime(frame[date_col], errors="coerce", dayfirst=True)
    frame["amount_aed"] = parse_amount(frame[amount_col])
    if area_col and area_col in frame:
        frame["area_sqm"] = parse_amount(frame[area_col])
    if community_col and community_col in frame:
        frame["community"] = frame[community_col].fillna("Unspecified").astype(str)
    if type_col and type_col in frame:
        frame["property_type"] = frame[type_col].fillna("Unspecified").astype(str)
    frame = frame.dropna(subset=["transaction_date", "amount_aed"]).copy()
    if frame.empty:
        raise ValueError("No rows have both a valid transaction date and numeric amount. Check your column mappings.")
    return frame
