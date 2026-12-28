from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
from data_utils import read_property_file, prepare_transactions

st.set_page_config(page_title="Dubai Property Intelligence",page_icon="🏙️",layout="wide",initial_sidebar_state="collapsed")
ROOT=Path(__file__).parent
DATA=ROOT/"data"
monthly=pd.read_csv(DATA/"dld_monthly_2026.csv")
areas=pd.read_csv(DATA/"dld_top_areas_2026.csv")
types=pd.read_csv(DATA/"dld_property_types_2026.csv")
monthly["month_date"]=pd.to_datetime(monthly["month"].astype(str)+"-01",format="%Y-%m-%d")
st.markdown("""
<style>
.block-container{padding:1.4rem clamp(1rem,3vw,2.5rem) 3rem;max-width:1500px}
.hero{padding:28px 32px;border-radius:18px;background:linear-gradient(115deg,#172554,#6941a5);color:#fff;margin-bottom:18px}
.hero .eyebrow{font-size:11px;letter-spacing:2px;color:#d9c8ff;font-weight:700}
.hero h1{font-size:38px;margin:6px 0;color:#fff}.hero p{margin:0;color:#eee8ff}
div[data-testid="stMetric"]{background:#11182a;border:1px solid #303b59;padding:14px;border-radius:14px}
@media(max-width:760px){.block-container{padding:.9rem .8rem 2rem}.hero{padding:20px 18px}.hero h1{font-size:29px}.hero p{font-size:13px}div[data-testid="stMetric"]{padding:10px}div[data-testid="stMetricLabel"] p{font-size:12px}div[data-testid="stMetricValue"]{font-size:20px;white-space:normal;overflow-wrap:anywhere}}
</style>
<div class="hero"><div class="eyebrow">DUBAI REAL ESTATE · OFFICIAL DLD DATA</div><h1>Property Intelligence</h1><p>Registered market activity · Community benchmarks · Property mix</p></div>
""",unsafe_allow_html=True)
st.caption("Publisher: Dubai Land Department (DLD) · Source extract dated 28 December 2026 · Currency: AED")
st.subheader("Market filters")
metric_labels={"source_records":"Source records","distinct_reference_numbers":"Distinct references","reported_value_sum_aed":"Reported value (AED)","median_record_value_aed":"Median value (AED)"}
metric=st.radio("Monthly measure",list(metric_labels),format_func=lambda x:metric_labels[x],horizontal=True,key="property_metric",help="Tap a measure to update the monthly chart. No typing or search field is required.")
with st.expander("Downloads"):
    d1,d2=st.columns(2)
    d1.download_button("Download monthly summary",monthly.drop(columns=["month_date"]).to_csv(index=False).encode(),"dld_monthly_2026_summary.csv","text/csv",use_container_width=True)
    d2.download_button("Download top-area summary",areas.to_csv(index=False).encode(),"dld_top_areas_2026.csv","text/csv",use_container_width=True)

records=int(monthly.source_records.sum())
refs=int(monthly.distinct_reference_numbers.sum())
value=float(monthly.reported_value_sum_aed.sum())
k1,k2=st.columns(2)
k1.metric("Source records",f"{records:,}")
k2.metric("Distinct reference numbers*",f"{refs:,}")
k3,k4=st.columns(2)
k3.metric("Sum of reported row values",f"AED {value/1e9:,.1f}B")
k4.metric("Coverage","Jan–28 Dec 2026")
st.caption("*Reference counts are summed month by month; the same reference may appear in multiple months. Reported values are source-row sums, not deduplicated transaction totals.")

st.subheader("Monthly market activity")
fig=px.bar(monthly,x="month_date",y=metric,labels={"month_date":"Month",metric:metric.replace("_"," ").title()},text_auto=".2s")
fig.update_xaxes(type="date",tickformat="%b",dtick="M1")
fig.update_layout(height=400,margin=dict(t=20,b=30))
st.plotly_chart(fig,use_container_width=True,config={"responsive":True,"displayModeBar":False})

st.subheader("Most active communities")
community_fig=px.bar(areas.sort_values("source_records"),x="source_records",y="community",orientation="h",labels={"source_records":"Source records","community":"Community"})
community_fig.update_layout(height=540,margin=dict(l=10,r=10,t=20,b=20))
st.plotly_chart(community_fig,use_container_width=True,config={"responsive":True,"displayModeBar":False})

st.subheader("Property type mix")
type_fig=px.pie(types,names="property_type",values="source_records",hole=.58)
type_fig.update_layout(height=380,margin=dict(t=20,b=20),legend=dict(orientation="h",y=-.15))
st.plotly_chart(type_fig,use_container_width=True,config={"responsive":True,"displayModeBar":False})

st.subheader("Community benchmark")
benchmark=areas.rename(columns={"community":"Community","source_records":"Source records","distinct_reference_numbers":"Distinct reference numbers","reported_value_sum_aed":"Sum of reported row values (AED)","median_record_value_aed":"Median row value (AED)"})
st.dataframe(benchmark,use_container_width=True,hide_index=True)

st.subheader("Explore full DLD transaction export")
st.write("Upload the original DLD CSV/XLSX for transaction-level exploration. The 50 MB source file is not duplicated in this repository; bundled charts use source-derived aggregate extracts.")
uploaded=st.file_uploader("Optional: upload full DLD transactions CSV/XLSX",type=["csv","xlsx"])
if uploaded is not None:
    try:
        raw=read_property_file(uploaded)
        date_col="INSTANCE_DATE" if "INSTANCE_DATE" in raw else None
        amount_col="TRANS_VALUE" if "TRANS_VALUE" in raw else None
        area_col="ACTUAL_AREA" if "ACTUAL_AREA" in raw else None
        community_col="AREA_EN" if "AREA_EN" in raw else None
        type_col="PROP_TYPE_EN" if "PROP_TYPE_EN" in raw else None
        if not date_col or not amount_col:
            st.error("The uploaded file must include INSTANCE_DATE and TRANS_VALUE.")
        else:
            detail=prepare_transactions(raw,date_col,amount_col,area_col,community_col,type_col)
            st.success(f"Loaded {len(raw):,} source rows; {len(detail):,} rows have valid dates and numeric values.")
            lo,hi=detail.transaction_date.min().date(),detail.transaction_date.max().date()
            period=st.date_input("Detail date range",value=(lo,hi),min_value=lo,max_value=hi)
            if isinstance(period,tuple) and len(period)==2:
                detail=detail[(detail.transaction_date.dt.date>=period[0])&(detail.transaction_date.dt.date<=period[1])]
            st.metric("Filtered source rows",f"{len(detail):,}")
            if "community" in detail:
                community=st.selectbox("Community detail",["All"]+sorted(detail.community.dropna().unique()))
                if community!="All": detail=detail[detail.community.eq(community)]
            st.dataframe(detail.sort_values("transaction_date",ascending=False).head(5000),use_container_width=True,hide_index=True)
            st.download_button("Download filtered detail (first 5,000 rows)",detail.head(5000).to_csv(index=False).encode(),"dld_filtered_detail.csv","text/csv")
    except Exception as exc:
        st.error(f"Could not process the DLD file: {exc}")

with st.expander("Data provenance and limitations"):
    st.markdown("""
    - Publisher: Dubai Land Department.
    - Source: DLD Real Estate Transactions CSV downloaded on 28 December 2026.
    - Coverage: 1 January–28 December 2026; no 2024–2025 historical dataset is bundled.
    - The source has 213,792 rows and 206,633 distinct transaction reference numbers. Repeated references can have differing row values.
    - Reported-value sums are calculated across source rows and may not equal a deduplicated registered transaction total.
    - Rental yield, asking prices and property valuations are not inferred from sales transaction data.
    """)
st.caption("Built with Python · Pandas · Plotly · Streamlit")
