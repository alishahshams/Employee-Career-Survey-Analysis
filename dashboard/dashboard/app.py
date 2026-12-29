from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Employee Career Survey Analysis",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- GLOBAL STYLES & ANIMATIONS ----------
st.markdown("""
<style>
  @keyframes gradientShift {
    0%   { background-position: 0% 50%; }
    50%  { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
  }
  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(16px); }
    to   { opacity: 1; transform: translateY(0); }
  }
  @keyframes pulseDot {
    0%, 100% { transform: scale(1); opacity: 1; }
    50%      { transform: scale(1.35); opacity: 0.6; }
  }

  /* Clean Light Canvas (Mobile + PC Safe) */
  .stApp {
    background: linear-gradient(180deg, #f1f5f9 0%, #f8fafc 45%, #eef2ff 100%) !important;
    color: #0f172a !important;
  }
  .block-container {
    padding-top: 1.2rem !important;
    padding-bottom: 2.5rem !important;
    max-width: 1380px !important;
  }

  /* Sidebar Styling */
  section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%) !important;
    border-right: 1px solid rgba(148, 163, 184, 0.15) !important;
  }
  section[data-testid="stSidebar"] * {
    color: #f8fafc !important;
  }
  section[data-testid="stSidebar"] .stMultiSelect span[data-baseweb="tag"] {
    background: linear-gradient(135deg, #2563eb, #0ea5e9) !important;
    color: #ffffff !important;
    border-radius: 6px !important;
    border: none !important;
  }
  section[data-testid="stSidebar"] div[data-baseweb="select"] > div {
    background: #1e293b !important;
    border: 1px solid #334155 !important;
    border-radius: 8px !important;
  }

  /* Hero Banner */
  .hero-banner {
    background: linear-gradient(-45deg, #0f172a, #1e3a8a, #2563eb, #0ea5e9);
    background-size: 300% 300%;
    animation: gradientShift 10s ease infinite, fadeUp 0.6s ease both;
    padding: 28px 32px;
    border-radius: 18px;
    color: #ffffff !important;
    box-shadow: 0 14px 32px rgba(37, 99, 235, 0.22);
    margin-bottom: 20px;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 16px;
  }
  .hero-title {
    font-size: 2rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    margin: 0;
    color: #ffffff !important;
    line-height: 1.2;
  }
  .hero-sub {
    font-size: 0.96rem;
    color: #dbeafe !important;
    margin-top: 6px;
    font-weight: 400;
  }
  .live-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: rgba(255, 255, 255, 0.16);
    border: 1px solid rgba(255, 255, 255, 0.28);
    backdrop-filter: blur(8px);
    padding: 7px 14px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 600;
    color: #ffffff !important;
  }
  .live-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #34d399;
    animation: pulseDot 1.8s infinite;
    display: inline-block;
  }

  /* Animated KPI Cards */
  .kpi-card {
    background: #ffffff !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 14px !important;
    padding: 18px 18px 16px 18px !important;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05) !important;
    position: relative;
    overflow: hidden;
    transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
    animation: fadeUp 0.6s ease both;
    margin-bottom: 8px;
  }
  .kpi-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 26px rgba(37, 99, 235, 0.14) !important;
    border-color: #93c5fd !important;
  }
  .kpi-stripe {
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 4px;
  }
  .kpi-label {
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #475569 !important;
    margin-bottom: 6px;
  }
  .kpi-value {
    font-size: 1.85rem;
    font-weight: 800;
    color: #0f172a !important;
    font-variant-numeric: tabular-nums;
    line-height: 1.15;
  }
  .kpi-sub {
    font-size: 0.76rem;
    color: #64748b !important;
    margin-top: 6px;
  }

  /* Pill-Style Animated Tabs */
  div[data-testid="stTabs"] button[role="tab"] {
    background: #ffffff !important;
    color: #334155 !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 999px !important;
    padding: 8px 18px !important;
    margin-right: 6px !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    transition: all 0.22s ease !important;
  }
  div[data-testid="stTabs"] button[role="tab"]:hover {
    border-color: #2563eb !important;
    color: #1d4ed8 !important;
    transform: translateY(-1px);
  }
  div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
    background: linear-gradient(135deg, #2563eb, #0ea5e9) !important;
    color: #ffffff !important;
    border-color: transparent !important;
    box-shadow: 0 6px 14px rgba(37, 99, 235, 0.28) !important;
  }
  div[data-testid="stTabs"] div[role="tablist"] {
    gap: 4px;
    border-bottom: none !important;
    padding-bottom: 8px;
    flex-wrap: wrap;
  }
  div[data-baseweb="tab-highlight"] {
    display: none !important;
  }

  /* Insight Callout Box */
  .insight-box {
    background: linear-gradient(90deg, #eff6ff 0%, #f0f9ff 100%);
    border-left: 4px solid #2563eb;
    border-radius: 10px;
    padding: 12px 16px;
    margin: 8px 0 14px 0;
    color: #1e3a8a !important;
    font-size: 0.9rem;
    font-weight: 500;
    animation: fadeUp 0.45s ease both;
  }

  /* Plotly Chart Card */
  div[data-testid="stPlotlyChart"] {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 10px;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.04);
    transition: transform 0.25s ease, box-shadow 0.25s ease;
    animation: fadeUp 0.55s ease both;
  }
  div[data-testid="stPlotlyChart"]:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 24px rgba(15, 23, 42, 0.08);
  }

  /* Download Button */
  div[data-testid="stDownloadButton"] button {
    background: linear-gradient(135deg, #2563eb, #0ea5e9) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    padding: 0.5rem 1.2rem !important;
    box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25) !important;
  }

  /* Sidebar Summary Pill */
  .sidebar-badge {
    background: rgba(59, 130, 246, 0.18);
    border: 1px solid rgba(96, 165, 250, 0.35);
    border-radius: 10px;
    padding: 10px 12px;
    font-size: 0.82rem;
    margin-top: 12px;
    color: #e0f2fe !important;
  }

  /* Mobile Responsive Tweaks */
  @media (max-width: 768px) {
    .hero-banner { padding: 20px; }
    .hero-title { font-size: 1.45rem; }
    .kpi-value { font-size: 1.55rem; }
    div[data-testid="stTabs"] button[role="tab"] {
      padding: 6px 12px !important;
      font-size: 0.78rem !important;
      margin-bottom: 4px !important;
    }
  }

  /* Accessibility */
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
      animation: none !important;
      transition: none !important;
    }
  }
</style>
""", unsafe_allow_html=True)

DATA_PATH = Path("data/processed/cleaned_employee_survey.csv")

@st.cache_data
def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    df.columns = df.columns.str.strip()
    return df

def style_fig(fig, height=390):
    fig.update_layout(
        template="plotly_white",
        height=height,
        margin=dict(l=20, r=20, t=54, b=24),
        font=dict(family="Segoe UI, Roboto, sans-serif", color="#1e293b", size=12),
        title=dict(font=dict(size=15, color="#0f172a"), x=0.01),
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        hoverlabel=dict(bgcolor="#0f172a", font_color="#ffffff", bordercolor="#2563eb"),
        transition=dict(duration=500, easing="cubic-in-out"),
    )
    fig.update_xaxes(showgrid=False, linecolor="#e2e8f0")
    fig.update_yaxes(gridcolor="#f1f5f9", linecolor="#e2e8f0")
    return fig

def kpi_card(label: str, value: str, sub: str, gradient: str, delay: float) -> str:
    return f"""
    <div class="kpi-card" style="animation-delay:{delay}s;">
      <div class="kpi-stripe" style="background:{gradient};"></div>
      <div class="kpi-label">{label}</div>
      <div class="kpi-value">{value}</div>
      <div class="kpi-sub">{sub}</div>
    </div>
    """

if not DATA_PATH.exists():
    st.error(f"Dataset not found at `{DATA_PATH}`. Please verify the file path.")
    st.stop()

df = load_data()

# ---------- SIDEBAR ----------
st.sidebar.markdown("## 📊 HR Analytics")
st.sidebar.caption("Filter the dataset dynamically across all charts and KPIs.")
depts = sorted(df["dept"].dropna().unique())
salary_order = [s for s in ["low", "medium", "high"] if s in df["salary"].dropna().unique()]

selected_depts = st.sidebar.multiselect("Department", depts, default=depts)
selected_salaries = st.sidebar.multiselect("Salary Band", salary_order, default=salary_order)

filtered = df[(df["dept"].isin(selected_depts)) & (df["salary"].isin(selected_salaries))]

if filtered.empty:
    st.warning("Selected filters matched 0 employees. Please select at least one department and salary band.")
    st.stop()

pct_shown = (len(filtered) / len(df)) * 100
st.sidebar.markdown(
    f'<div class="sidebar-badge">Showing <strong>{len(filtered):,}</strong> of <strong>{len(df):,}</strong> employees ({pct_shown:.1f}%)</div>',
    unsafe_allow_html=True,
)

# ---------- HERO HEADER ----------
st.markdown(f"""
<div class="hero-banner">
  <div>
    <h1 class="hero-title">Employee Career Survey Analysis</h1>
    <div class="hero-sub">Interactive HR Analytics — Satisfaction, Workload, Promotions, Salary Trends &amp; Retention Risk</div>
  </div>
  <div class="live-pill"><span class="live-dot"></span> Live HR Analytics &bull; {len(filtered):,} Records</div>
</div>
""", unsafe_allow_html=True)

# ---------- ANIMATED KPI ROW ----------
k1, k2, k3, k4, k5 = st.columns(5)
with k1:
    st.markdown(kpi_card("Total Employees", f"{len(filtered):,}", "Filtered headcount", "linear-gradient(90deg,#2563eb,#3b82f6)", 0.05), unsafe_allow_html=True)
with k2:
    st.markdown(kpi_card("Avg Satisfaction", f"{filtered['satisfaction_level'].mean():.2f}", "Scale: 0.00 – 1.00", "linear-gradient(90deg,#10b981,#34d399)", 0.10), unsafe_allow_html=True)
with k3:
    st.markdown(kpi_card("Avg Evaluation", f"{filtered['last_evaluation'].mean():.2f}", "Performance rating", "linear-gradient(90deg,#06b6d4,#0ea5e9)", 0.15), unsafe_allow_html=True)
with k4:
    st.markdown(kpi_card("Promotion Rate (5 Yrs)", f"{filtered['promotion_last_5years'].mean() * 100:.2f}%", "Promoted employees", "linear-gradient(90deg,#f59e0b,#fbbf24)", 0.20), unsafe_allow_html=True)
with k5:
    st.markdown(kpi_card("Avg Monthly Hours", f"{filtered['average_montly_hours'].mean():.2f}", "Average workload", "linear-gradient(90deg,#ef4444,#f43f5e)", 0.25), unsafe_allow_html=True)

st.write("")

# ---------- TABS ----------
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🏢 Department Overview",
    "💰 Salary & Tenure",
    "⚡ Workload & Burnout",
    "🔥 Correlation Heatmap",
    "🎯 Unpromoted Top Performers",
])

with tab1:
    dept_sat = filtered.groupby("dept", as_index=False)["satisfaction_level"].mean().sort_values("satisfaction_level", ascending=False)
    best_dept = dept_sat.iloc[0]
    low_dept = dept_sat.iloc[-1]
    st.markdown(
        f'<div class="insight-box">💡 <strong>Key Insight:</strong> Highest satisfaction is in <strong>{best_dept["dept"].title()}</strong> ({best_dept["satisfaction_level"]:.3f}), while <strong>{low_dept["dept"].title()}</strong> is lowest ({low_dept["satisfaction_level"]:.3f}).</div>',
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns(2)
    dept_cnt = filtered["dept"].value_counts().reset_index()
    dept_cnt.columns = ["dept", "count"]
    fig1 = px.bar(dept_cnt, x="dept", y="count", color="count", color_continuous_scale="Blues", title="Employees by Department")
    fig1.update_layout(coloraxis_showscale=False)
    c1.plotly_chart(style_fig(fig1), use_container_width=True)

    fig2 = px.bar(dept_sat, x="dept", y="satisfaction_level", color="satisfaction_level", color_continuous_scale="Teal", title="Average Satisfaction by Department")
    fig2.update_layout(coloraxis_showscale=False)
    c2.plotly_chart(style_fig(fig2), use_container_width=True)

with tab2:
    sal_top = filtered["salary"].value_counts().idxmax()
    sal_pct = (filtered["salary"].value_counts().max() / len(filtered)) * 100
    st.markdown(
        f'<div class="insight-box">💡 <strong>Key Insight:</strong> The largest salary band is <strong>{sal_top.title()}</strong>, representing <strong>{sal_pct:.1f}%</strong> of the selected workforce.</div>',
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns(2)
    fig3 = px.pie(
        filtered, names="salary", hole=0.52, title="Employee Distribution by Salary Band",
        color="salary", color_discrete_map={"low": "#ef4444", "medium": "#f59e0b", "high": "#10b981"},
    )
    fig3.update_traces(textposition="inside", textinfo="percent+label")
    c1.plotly_chart(style_fig(fig3), use_container_width=True)

    tenure = filtered.groupby("time_spend_company", as_index=False)[["satisfaction_level", "last_evaluation"]].mean()
    fig4 = px.line(
        tenure, x="time_spend_company", y=["satisfaction_level", "last_evaluation"], markers=True,
        title="Satisfaction & Evaluation Trend by Tenure",
        color_discrete_sequence=["#2563eb", "#10b981"],
    )
    fig4.update_layout(hovermode="x unified", legend_title_text="Metric")
    c2.plotly_chart(style_fig(fig4), use_container_width=True)

with tab3:
    proj = filtered.groupby("number_project", as_index=False)[["satisfaction_level", "average_montly_hours"]].mean()
    peak_proj = proj.loc[proj["satisfaction_level"].idxmax()]
    st.markdown(
        f'<div class="insight-box">💡 <strong>Key Insight:</strong> Satisfaction peaks at <strong>{int(peak_proj["number_project"])} projects</strong> ({peak_proj["satisfaction_level"]:.3f} avg score, {peak_proj["average_montly_hours"]:.1f} hrs/month).</div>',
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns(2)
    fig5 = px.bar(
        proj, x="number_project", y="satisfaction_level",
        color="satisfaction_level", color_continuous_scale="Sunset",
        title="Avg Satisfaction by Project Count",
    )
    fig5.update_layout(coloraxis_showscale=False)
    c1.plotly_chart(style_fig(fig5), use_container_width=True)

    sample = filtered.sample(min(2000, len(filtered)), random_state=42)
    fig6 = px.scatter(
        sample, x="average_montly_hours", y="satisfaction_level", color="salary", opacity=0.6,
        color_discrete_map={"low": "#ef4444", "medium": "#f59e0b", "high": "#10b981"},
        title="Monthly Hours vs Satisfaction (2,000 Sample)",
    )
    c2.plotly_chart(style_fig(fig6), use_container_width=True)

with tab4:
    st.markdown(
        '<div class="insight-box">💡 <strong>Key Insight:</strong> Darker blue and red cells highlight the strongest positive and negative relationships across performance, workload, and promotions.</div>',
        unsafe_allow_html=True,
    )
    corr_cols = [
        "satisfaction_level", "last_evaluation", "number_project",
        "average_montly_hours", "time_spend_company", "Work_accident", "promotion_last_5years",
    ]
    corr = filtered[corr_cols].corr().round(2)
    fig7 = px.imshow(corr, text_auto=True, color_continuous_scale="RdBu_r", zmin=-1, zmax=1, title="Feature Correlation Heatmap")
    st.plotly_chart(style_fig(fig7, height=480), use_container_width=True)

with tab5:
    watch = filtered[
        (filtered["last_evaluation"] >= 0.85) &
        (filtered["time_spend_company"] >= 3) &
        (filtered["promotion_last_5years"] == 0)
    ].sort_values(["last_evaluation", "satisfaction_level"], ascending=[False, True])
    st.markdown(
        f'<div class="insight-box">🎯 <strong>Retention Alert:</strong> Found <strong>{len(watch):,}</strong> high-performing employees (evaluation &ge; 0.85, tenure &ge; 3 yrs) with zero promotions in the last 5 years.</div>',
        unsafe_allow_html=True,
    )
    st.dataframe(watch.head(50), use_container_width=True)
    st.download_button(
        "⬇ Download Watchlist CSV",
        data=watch.to_csv(index=False).encode("utf-8"),
        file_name="unpromoted_top_performers.csv",
        mime="text/csv",
    )