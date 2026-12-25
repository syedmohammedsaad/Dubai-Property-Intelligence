import pandas as pd
import plotly.express as px
import streamlit as st
from data_utils import (DATE_CANDIDATES, AMOUNT_CANDIDATES, AREA_CANDIDATES, COMMUNITY_CANDIDATES, TYPE_CANDIDATES, find_column, read_property_file, prepare_transactions)

st.set_page_config(page_title="Dubai Property Intelligence",page_icon="🏙️",layout="wide")
st.markdown("<div style='padding:22px 26px;border-radius:18px;background:linear-gradient(110deg,#172554,#7c3aed);color:white'><div style='font-size:13px;letter-spacing:2px'>DUBAI REAL ESTATE ANALYTICS</div><h1 style='margin:6px 0;color:white'>Property Intelligence</h1><div>Transaction evidence · Area benchmarking · Market research</div></div>",unsafe_allow_html=True)
st.caption("Official Dubai Land Department transaction data · No synthetic transactions")
st.markdown("[DLD official real-estate data and CSV downloads](https://dubailand.gov.ae/en/open-data/real-estate-data/) · [Data.Dubai](https://data.dubai/) · [Dubai Pulse DLD catalogue](https://www.dubaipulse.gov.ae/data/dld-transactions)")
st.info("The Data.Dubai URL returned an access-rejection page during testing. Use the DLD official Real Estate Data page and its Transactions → Download as CSV option where available.")
uploaded=st.file_uploader("Upload an official DLD transaction export (CSV or XLSX)",type=["csv","xlsx"])
if uploaded is None:
    st.info("Upload a real DLD transaction export to activate the analysis. No demo transactions are generated.")
    st.markdown("**Expected DLD transaction fields**: Transaction Date, Amount, Transaction Size (sq.m), Property Size (sq.m), Area, Property Type, Master Project and Project.")
    st.stop()
try:
    raw=read_property_file(uploaded)
    st.success(f"Loaded {len(raw):,} source rows · {len(raw.columns)} columns")
except Exception as exc:
    st.error(f"Unable to read the source file: {exc}")
    st.stop()

cols=list(raw.columns)
def default(candidates):
    found=find_column(cols,candidates)
    return cols.index(found)+1 if found in cols else 0

st.subheader("Map source columns")
a,b,c=st.columns(3)
with a: date_col=st.selectbox("Transaction date",["—"]+cols,index=default(DATE_CANDIDATES))
with b: amount_col=st.selectbox("Transaction amount (AED)",["—"]+cols,index=default(AMOUNT_CANDIDATES))
with c: area_col=st.selectbox("Area measurement (sq.m)",["—"]+cols,index=default(AREA_CANDIDATES))
d,e=st.columns(2)
with d: community_col=st.selectbox("Community / area",["—"]+cols,index=default(COMMUNITY_CANDIDATES))
with e: type_col=st.selectbox("Property type",["—"]+cols,index=default(TYPE_CANDIDATES))
if date_col=="—" or amount_col=="—":
    st.warning("Transaction date and amount are required. Choose the correct source columns.")
    st.stop()
try:
    df=prepare_transactions(raw,date_col,amount_col,area_col if area_col!="—" else None,community_col if community_col!="—" else None,type_col if type_col!="—" else None)
except Exception as exc:
    st.error(str(exc))
    st.stop()

min_d,max_d=df.transaction_date.min().date(),df.transaction_date.max().date()
date_range=st.date_input("Transaction date range",value=(min_d,max_d),min_value=min_d,max_value=max_d)
if isinstance(date_range,tuple) and len(date_range)==2:
    df=df[(df.transaction_date.dt.date>=date_range[0])&(df.transaction_date.dt.date<=date_range[1])]
if "community" in df:
    choices=sorted(df.community.dropna().unique())
    selected=st.multiselect("Filter communities / areas",choices)
    if selected: df=df[df.community.isin(selected)]
if df.empty:
    st.warning("No records match the selected filters.")
    st.stop()

k1,k2,k3,k4=st.columns(4)
k1.metric("Transactions",f"{len(df):,}")
k2.metric("Total transaction value",f"AED {df.amount_aed.sum()/1e9:,.2f}B")
k3.metric("Median transaction value",f"AED {df.amount_aed.median():,.0f}")
if "area_sqm" in df and df.area_sqm.gt(0).any():
    k4.metric("Median price / sq.m",f"AED {df.loc[df.area_sqm.gt(0),'amount_aed'].div(df.loc[df.area_sqm.gt(0),'area_sqm']).median():,.0f}")
else:
    k4.metric("Median price / sq.m","Not available")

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
    type_mix=df.groupby("property_type").size().reset_index(name="transactions").sort_values("transactions",ascending=False)
    st.plotly_chart(px.bar(type_mix,x="property_type",y="transactions"),use_container_width=True)
with st.expander("Data quality and source audit"):
    st.write({"source_file":uploaded.name,"source_rows":len(raw),"valid_transaction_rows":len(df),"date_start":str(df.transaction_date.min().date()),"date_end":str(df.transaction_date.max().date()),"mapped_date_column":date_col,"mapped_amount_column":amount_col,"mapped_area_column":area_col,"area_unit":"square metres only when the selected source column explicitly states sq.m","missing_or_invalid_source_values":int(len(raw)-len(df))})
    st.dataframe(raw.head(20),use_container_width=True)
st.dataframe(df.sort_values("transaction_date",ascending=False),use_container_width=True,hide_index=True)
st.download_button("Download filtered transaction records",df.to_csv(index=False).encode("utf-8"),"dubai_dld_filtered_transactions.csv","text/csv")
with st.expander("Interpretation limits"):
    st.warning("Registered transaction prices are not asking prices or guaranteed valuations. Rental yield requires a separate genuine rent dataset. Do not compare per-area metrics unless the source measurement unit is confirmed.")
