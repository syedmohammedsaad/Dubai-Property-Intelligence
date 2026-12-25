import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Dubai Property Intelligence",page_icon="🏙️",layout="wide")
st.markdown("<div style='padding:22px 26px;border-radius:18px;background:linear-gradient(110deg,#172554,#7c3aed);color:white'><div style='font-size:13px;letter-spacing:2px'>DUBAI REAL ESTATE ANALYTICS</div><h1 style='margin:6px 0;color:white'>Property Intelligence</h1><div>Transaction evidence · Area benchmarking · Market research</div></div>",unsafe_allow_html=True)
st.caption("Designed for official Dubai Land Department (DLD) open-data extracts. No sample transactions are generated.")
st.markdown("[Find official datasets on Data.Dubai](https://data.dubai/) · [DLD transactions on Dubai Pulse](https://www.dubaipulse.gov.ae/data/dld-transactions)")
uploaded=st.file_uploader("Upload an official DLD transaction export (CSV or XLSX)",type=["csv","xlsx"])
if uploaded is None:
    st.info("Upload a real DLD export to begin. The dashboard intentionally contains no invented property records.")
    st.markdown("**What you can analyse:** registered transaction volume, disclosed value, median price per area unit, neighbourhood and property-type mix, and trends over time.")
    st.stop()
try:
    raw=pd.read_csv(uploaded) if uploaded.name.lower().endswith(".csv") else pd.read_excel(uploaded)
    raw.columns=[str(c).strip() for c in raw.columns]
    st.success(f"Loaded {len(raw):,} real source rows · {len(raw.columns)} columns")
except Exception as e:
    st.error(f"Unable to read file: {e}"); st.stop()

def find_col(names):
    lookup={c.lower().replace("_"," ").strip():c for c in raw.columns}
    for n in names:
        if n in lookup:return lookup[n]
    for c in raw.columns:
        norm=c.lower().replace("_"," ").strip()
        if any(n in norm for n in names):return c
    return None

st.subheader("Map source columns")
cols=list(raw.columns)
a,b,c=st.columns(3)
with a: date_col=st.selectbox("Transaction date",["—"]+cols,index=next((i+1 for i,x in enumerate(cols) if find_col(["transaction date","instance date","procedure date"])==x),0))
with b: amount_col=st.selectbox("Transaction amount (AED)",["—"]+cols,index=next((i+1 for i,x in enumerate(cols) if find_col(["transaction amount","actual worth","amount"])==x),0))
with c: area_col=st.selectbox("Area (sq ft or sq m)",["—"]+cols,index=next((i+1 for i,x in enumerate(cols) if find_col(["area","procedure area"])==x),0))
d,e=st.columns(2)
with d: district_col=st.selectbox("Area / community",["—"]+cols,index=next((i+1 for i,x in enumerate(cols) if find_col(["area name","master project","community","project"])==x),0))
with e: type_col=st.selectbox("Property type",["—"]+cols,index=next((i+1 for i,x in enumerate(cols) if find_col(["property type","property sub type","property usage"])==x),0))
if date_col=="—" or amount_col=="—":
    st.warning("Transaction date and amount are required. Choose the correct source columns above."); st.stop()
df=raw.copy()
df["transaction_date"]=pd.to_datetime(df[date_col],errors="coerce",dayfirst=False)
df["amount_aed"]=pd.to_numeric(df[amount_col].astype(str).str.replace(",",""),errors="coerce")
if area_col!="—":df["area_value"]=pd.to_numeric(df[area_col].astype(str).str.replace(",",""),errors="coerce")
if district_col!="—":df["community"]=df[district_col].astype(str)
if type_col!="—":df["property_type"]=df[type_col].astype(str)
df=df.dropna(subset=["transaction_date","amount_aed"])
if df.empty:st.error("No valid transaction date/amount pairs after parsing. Check the column mapping and source file."); st.stop()
min_d,max_d=df.transaction_date.min().date(),df.transaction_date.max().date()
date_range=st.date_input("Transaction date range",value=(min_d,max_d),min_value=min_d,max_value=max_d)
if isinstance(date_range,tuple) and len(date_range)==2:
    df=df[(df.transaction_date.dt.date>=date_range[0])&(df.transaction_date.dt.date<=date_range[1])]
if "community" in df:
    options=sorted(df.community.dropna().unique())
    selected=st.multiselect("Communities / areas",options)
    if selected:df=df[df.community.isin(selected)]
if df.empty:st.warning("No records match the selected filters.");st.stop()
k1,k2,k3,k4=st.columns(4)
k1.metric("Transactions",f"{len(df):,}")
k2.metric("Total value",f"AED {df.amount_aed.sum()/1e9:,.2f}B")
k3.metric("Median transaction",f"AED {df.amount_aed.median():,.0f}")
k4.metric("Median price / area",f"AED {df.amount_aed.div(df.area_value).replace([float('inf')],pd.NA).dropna().median():,.0f}" if "area_value" in df and df.area_value.gt(0).any() else "Not available")
left,right=st.columns(2)
with left:
    monthly=df.set_index("transaction_date").resample("MS").agg(transactions=("amount_aed","size"),value_aed=("amount_aed","sum")).reset_index()
    st.subheader("Market activity over time")
    st.plotly_chart(px.bar(monthly,x="transaction_date",y="transactions",labels={"transaction_date":"Month","transactions":"Transactions"}),use_container_width=True)
with right:
    st.subheader("Transaction value distribution")
    st.plotly_chart(px.histogram(df,x="amount_aed",nbins=45,labels={"amount_aed":"Transaction value (AED)"}),use_container_width=True)
if "community" in df:
    st.subheader("Community benchmark")
    bench=df.groupby("community").agg(transactions=("amount_aed","size"),median_value_aed=("amount_aed","median")).reset_index().sort_values("transactions",ascending=False).head(20)
    st.plotly_chart(px.bar(bench,x="community",y="median_value_aed",hover_data=["transactions"],labels={"community":"Community","median_value_aed":"Median transaction (AED)"}),use_container_width=True)
if "property_type" in df:
    st.subheader("Property type mix")
    st.plotly_chart(px.bar(df.groupby("property_type").size().reset_index(name="transactions").sort_values("transactions",ascending=False),x="property_type",y="transactions"),use_container_width=True)
with st.expander("Data quality and source audit"):
    st.write({"source_file":uploaded.name,"rows_loaded":len(raw),"valid_transaction_rows":len(df),"date_start":str(df.transaction_date.min().date()),"date_end":str(df.transaction_date.max().date()),"missing_amount_after_parse":int(df.amount_aed.isna().sum()),"columns":cols})
    st.dataframe(raw.head(20),use_container_width=True)
st.download_button("Download filtered transaction records",df.to_csv(index=False).encode(),"dubai_dld_filtered_transactions.csv","text/csv")
