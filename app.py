import streamlit as st
import pandas as pd
import plotly.express as px
import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(layout="wide")

st.title("🚇 Metro Construction Health Monitor")
st.success("✅ System actively monitoring project health and flagging risks in real-time")

# ---------------- LOAD DATA ----------------
df = pd.read_csv("hackathon_rfi_dataset.csv")

# Convert dates
df['raised_date'] = pd.to_datetime(df['raised_date'])
df['sla_deadline'] = pd.to_datetime(df['sla_deadline'])
df['closed_date'] = pd.to_datetime(df['closed_date'])

# ---------------- FILTERS ----------------
st.sidebar.header("Filters")

package = st.sidebar.multiselect("Package", df['package'].unique())
station = st.sidebar.multiselect("Station", df['station'].unique())
result = st.sidebar.multiselect("Result", df['result'].unique())

filtered_df = df.copy()

if package:
    filtered_df = filtered_df[filtered_df['package'].isin(package)]
if station:
    filtered_df = filtered_df[filtered_df['station'].isin(station)]
if result:
    filtered_df = filtered_df[filtered_df['result'].isin(result)]

# ---------------- NO DATA WARNING ----------------
if filtered_df.empty:
    st.warning("⚠️ No data matches selected filters. Try different filters.")

# ---------------- METRICS ----------------
st.subheader("📊 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

total = len(filtered_df)
open_rfi = filtered_df['closed_date'].isna().sum()

sla_breach = ((filtered_df['closed_date'].isna()) &
              (filtered_df['sla_deadline'] < pd.Timestamp.now())).sum()

rejection_rate = (filtered_df['result'] == 'REJECTED').mean() * 100

col1.metric("Total RFIs", total)
col2.metric("Open RFIs", open_rfi)
col3.metric("SLA Breaches", sla_breach)
col4.metric("Rejection %", f"{rejection_rate:.2f}%")

# ---------------- DATA TABLE ----------------
st.subheader("📋 Data Table")
st.dataframe(filtered_df)

# ---------------- CHART 1: Closure Rate ----------------
closure = filtered_df.copy()
closure['closed'] = closure['closed_date'].notna()
closure_rate = closure.groupby('package')['closed'].mean().reset_index()

if len(closure_rate) > 1:
    st.subheader("📊 Closure Rate by Package")
    fig1 = px.bar(closure_rate, x='package', y='closed',
                  labels={'closed': 'Closure Rate'})
    st.plotly_chart(fig1, use_container_width=True)
else:
    st.info("Not enough data for Closure Rate chart")

# ---------------- CHART 2: SLA BREACH ----------------
filtered_df['sla_breach_flag'] = (
    (filtered_df['closed_date'].isna()) &
    (filtered_df['sla_deadline'] < pd.Timestamp.now())
)

sla_station = filtered_df.groupby('station')['sla_breach_flag'].sum().reset_index()

if len(sla_station) > 1 and sla_station['sla_breach_flag'].sum() > 0:
    st.subheader("🚨 SLA Breaches by Station")
    fig2 = px.bar(sla_station, x='station', y='sla_breach_flag')
    st.plotly_chart(fig2, use_container_width=True)
else:
    st.info("No meaningful SLA breach data to display")

# ---------------- CHART 3: MONTHLY TREND ----------------
filtered_df['month'] = filtered_df['raised_date'].dt.to_period('M').astype(str)
monthly = filtered_df.groupby(['month', 'result']).size().reset_index(name='count')

if len(monthly['month'].unique()) > 1:
    st.subheader("📅 Approval vs Rejection Over Time")
    fig3 = px.line(monthly, x='month', y='count', color='result')
    st.plotly_chart(fig3, use_container_width=True)
else:
    st.info("Not enough time variation for trend chart")

# ---------------- CHART 4: CONTRACTOR ----------------
contractor_perf = filtered_df.groupby('contractor_id')['result'] \
    .apply(lambda x: (x == 'REJECTED').mean() * 100).reset_index()

if len(contractor_perf) > 1 and contractor_perf['result'].max() > 0:
    st.subheader("🏗️ Contractor Rejection Rate")
    fig4 = px.bar(contractor_perf, x='contractor_id', y='result',
                  labels={'result': 'Rejection %'})
    st.plotly_chart(fig4, use_container_width=True)
else:
    st.info("No contractor comparison data available")

# ---------------- ALERTS ----------------
st.subheader("🚨 Alerts")

sla_breach_df = filtered_df[
    (filtered_df['closed_date'].isna()) &
    (filtered_df['sla_deadline'] < pd.Timestamp.now())
]

if not sla_breach_df.empty:
    ids = ', '.join(sla_breach_df['rfi_id'].tolist())
    st.error(f"""
🔴 CRITICAL: SLA Breach Detected

{len(sla_breach_df)} RFIs open past deadline.

Affected RFIs: {ids[:200]}...
""")

station_reject = filtered_df.groupby('station')['result'] \
    .apply(lambda x: (x == 'REJECTED').mean() * 100)

bad_station = station_reject[station_reject > 30]

if not bad_station.empty:
    st.warning(f"High rejection stations: {bad_station.to_dict()}")

repeat = filtered_df[filtered_df['result'] == 'REJECTED'] \
    .groupby(['station', 'activity_name']).size().reset_index(name='count')

repeat = repeat[repeat['count'] >= 3]

if not repeat.empty:
    st.warning("Repeated failures detected in some activities")

# ---------------- INSIGHTS ----------------
st.subheader("🧠 Key Insights")

contractor_reject = filtered_df.groupby('contractor_id')['result'] \
    .apply(lambda x: (x == 'REJECTED').mean() * 100)

if not contractor_reject.empty:
    top_contractor = contractor_reject.sort_values(ascending=False).head(1)

    if top_contractor.values[0] > 0:
        st.info(f"""
Top issue: Contractor {top_contractor.index[0]} has 
{top_contractor.values[0]:.2f}% rejection rate
""")
    else:
        st.success("✅ All contractors performing well")

# ---------------- PREDICTION ----------------
filtered_df['risk'] = 'LOW'

filtered_df.loc[
    (filtered_df['closed_date'].isna()) &
    (filtered_df['sla_deadline'] < pd.Timestamp.now()),
    'risk'
] = 'HIGH'

high_risk = filtered_df[filtered_df['risk'] == 'HIGH']

if not high_risk.empty:
    st.subheader("🔮 High Risk RFIs")
    st.dataframe(high_risk[['rfi_id', 'station', 'contractor_id']])

# ---------------- EXPORT REPORT ----------------
st.subheader("📥 Export Report")

# Add flags
export_df = filtered_df.copy()
export_df['is_open'] = export_df['closed_date'].isna()
export_df['sla_breach'] = (
    export_df['closed_date'].isna() &
    (export_df['sla_deadline'] < pd.Timestamp.now())
)

# File name with timestamp
file_name = f"rfi_report_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

csv = export_df.to_csv(index=False).encode('utf-8')

st.download_button(
    label="📄 Download Filtered Report",
    data=csv,
    file_name=file_name,
    mime='text/csv'
)

# Summary export
summary = pd.DataFrame({
    "Metric": ["Total RFIs", "Open RFIs", "SLA Breaches", "Rejection %"],
    "Value": [total, open_rfi, sla_breach, f"{rejection_rate:.2f}%"]
})

summary_csv = summary.to_csv(index=False).encode('utf-8')

st.download_button(
    label="📊 Download Summary Report",
    data=summary_csv,
    file_name="summary_report.csv",
    mime='text/csv'
)

# ---------------- END ----------------
st.markdown("---")