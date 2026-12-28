from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Employee Career Survey Analysis", page_icon="📊", layout="wide")

st.markdown("""
<style>
  .block-container { padding-top: 1.4rem; }
  div[data-testid="stMetric"] {
    background: #ffffff !important;
    border: 1px solid #e2e8f0 !important;
    border-top: 4px solid #2563eb !important;
    border-radius: 10px !important;
    padding: 14px 16px !important;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04) !important;
  }
  div[data-testid="stMetricLabel"],
  div[data-testid="stMetricLabel"] * {
    color: #334155 !important;
    font-weight: 600 !important;
    opacity: 1 !important;
  }
  div[data-testid="stMetricValue"],
  div[data-testid="stMetricValue"] * {
    color: #0f172a !important;
    font-weight: 700 !important;
    opacity: 1 !important;
  }
</style>
""", unsafe_allow_html=True)

DATA_PATH = Path("data/processed/cleaned_employee_survey.csv")

@st.cache_data
def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    df.columns = df.columns.str.strip()
    return df

if not DATA_PATH.exists():
    st.error(f"Dataset not found at `{DATA_PATH}`. Please check the file path.")
    st.stop()

df = load_data()

st.title("Employee Career Survey Analysis Dashboard")
st.caption("Interactive HR Analytics — Satisfaction, Workload, Promotions, Salary Trends & Retention Risk")

# Sidebar Filters
st.sidebar.header("Filters")
depts = sorted(df["dept"].dropna().unique())
salary_order = [s for s in ["low", "medium", "high"] if s in df["salary"].dropna().unique()]

selected_depts = st.sidebar.multiselect("Department", depts, default=depts)
selected_salaries = st.sidebar.multiselect("Salary Band", salary_order, default=salary_order)

filtered = df[(df["dept"].isin(selected_depts)) & (df["salary"].isin(selected_salaries))]

if filtered.empty:
    st.warning("Selected filters matched 0 employees. Please select at least one department and salary band.")
    st.stop()

# KPI Row
k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total Employees", f"{len(filtered):,}")
k2.metric("Avg Satisfaction", f"{filtered['satisfaction_level'].mean():.2f}")
k3.metric("Avg Evaluation", f"{filtered['last_evaluation'].mean():.2f}")
k4.metric("Promotion Rate (5 Yrs)", f"{filtered['promotion_last_5years'].mean() * 100:.2f}%")
k5.metric("Avg Monthly Hours", f"{filtered['average_montly_hours'].mean():.2f}")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Department Overview",
    "Salary & Tenure",
    "Workload & Burnout",
    "Correlation Heatmap",
    "Unpromoted Top Performers",
])

with tab1:
    c1, c2 = st.columns(2)
    dept_cnt = filtered["dept"].value_counts().reset_index()
    dept_cnt.columns = ["dept", "count"]
    c1.plotly_chart(px.bar(dept_cnt, x="dept", y="count", color="dept", title="Employees by Department"), use_container_width=True)

    dept_sat = filtered.groupby("dept", as_index=False)["satisfaction_level"].mean().sort_values("satisfaction_level", ascending=False)
    c2.plotly_chart(px.bar(dept_sat, x="dept", y="satisfaction_level", title="Average Satisfaction by Department"), use_container_width=True)

with tab2:
    c1, c2 = st.columns(2)
    c1.plotly_chart(
        px.pie(filtered, names="salary", hole=0.45, title="Employee Distribution by Salary Band",
               color="salary", color_discrete_map={"low": "#ef4444", "medium": "#f59e0b", "high": "#10b981"}),
        use_container_width=True
    )
    tenure = filtered.groupby("time_spend_company", as_index=False)[["satisfaction_level", "last_evaluation"]].mean()
    c2.plotly_chart(
        px.line(tenure, x="time_spend_company", y=["satisfaction_level", "last_evaluation"], markers=True,
                title="Satisfaction & Evaluation Trend by Tenure"),
        use_container_width=True
    )

with tab3:
    c1, c2 = st.columns(2)
    proj = filtered.groupby("number_project", as_index=False)[["satisfaction_level", "average_montly_hours"]].mean()
    c1.plotly_chart(px.bar(proj, x="number_project", y="satisfaction_level", title="Avg Satisfaction by Project Count"), use_container_width=True)
    sample = filtered.sample(min(2000, len(filtered)), random_state=42)
    c2.plotly_chart(
        px.scatter(sample, x="average_montly_hours", y="satisfaction_level", color="salary", opacity=0.65,
                   title="Monthly Hours vs Satisfaction (Sample)"),
        use_container_width=True
    )

with tab4:
    corr_cols = ["satisfaction_level", "last_evaluation", "number_project",
                 "average_montly_hours", "time_spend_company", "Work_accident", "promotion_last_5years"]
    corr = filtered[corr_cols].corr().round(2)
    st.plotly_chart(
        px.imshow(corr, text_auto=True, color_continuous_scale="RdBu_r", title="Feature Correlation Heatmap"),
        use_container_width=True
    )

with tab5:
    st.subheader("Top Performers Without Promotion (Evaluation ≥ 0.85, Tenure ≥ 3 Yrs)")
    watch = filtered[
        (filtered["last_evaluation"] >= 0.85) &
        (filtered["time_spend_company"] >= 3) &
        (filtered["promotion_last_5years"] == 0)
    ].sort_values(["last_evaluation", "satisfaction_level"], ascending=[False, True])
    st.dataframe(watch.head(50), use_container_width=True)
    st.download_button(
        "Download Watchlist CSV",
        data=watch.to_csv(index=False).encode("utf-8"),
        file_name="unpromoted_top_performers.csv",
        mime="text/csv",
    )