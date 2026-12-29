from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Employee Career Survey Analysis", page_icon="📊",
                   layout="wide", initial_sidebar_state="expanded")

# ---------- GLOBAL STYLES & ANIMATIONS ----------
st.markdown("""
<style>
@keyframes flow { 0%,100% { background-position:0% 50%; } 50% { background-position:100% 50%; } }
@keyframes fadeUp { from { opacity:0; transform:translateY(24px); } }
@keyframes fade { from { opacity:0; } }
@keyframes slide { from { opacity:0; transform:translateX(-30px); } }
@keyframes pulseDot { 50% { transform:scale(1.5); opacity:.5; } }
@keyframes float { to { transform:translate(-60px,40px) scale(1.25); } }
@keyframes sweep { from { transform:translateX(-100%); } to { transform:translateX(100%); } }
@keyframes roll { from { transform:translateY(0); } }
@keyframes grow { from { transform:scaleY(0); } }
@keyframes draw { from { stroke-dasharray:3000; stroke-dashoffset:3000; } to { stroke-dasharray:3000; stroke-dashoffset:0; } }
@keyframes glow { 50% { box-shadow:0 0 0 7px rgba(37,99,235,.14), 0 8px 20px rgba(37,99,235,.35); } }

.stApp { background:linear-gradient(120deg,#f1f5f9,#e0edff,#f8fafc,#e6fbff) !important; background-size:300% 300% !important;
  animation:flow 18s ease infinite; color:#0f172a !important; }
.block-container { padding-top:3.5rem !important; padding-bottom:2.5rem !important; max-width:1380px !important; }

section[data-testid="stSidebar"] { background:linear-gradient(180deg,#0f172a,#1e293b,#172554) !important; }
section[data-testid="stSidebar"] * { color:#f8fafc !important; }
section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] { animation:slide .8s ease backwards; }
section[data-testid="stSidebar"] span[data-baseweb="tag"] { background:linear-gradient(135deg,#2563eb,#0ea5e9) !important; border-radius:6px !important; transition:transform .2s; }
section[data-testid="stSidebar"] span[data-baseweb="tag"]:hover { transform:scale(1.08); }
section[data-testid="stSidebar"] div[data-baseweb="select"] > div { background:#1e293b !important; border:1px solid #334155 !important; }
.sidebar-badge { background:rgba(59,130,246,.18); border:1px solid rgba(96,165,250,.35); border-radius:10px; padding:10px 12px; font-size:.82rem; margin-top:12px; }

.hero-banner { position:relative; overflow:hidden; background:linear-gradient(-45deg,#0f172a,#1e3a8a,#2563eb,#0ea5e9); background-size:300% 300%;
  animation:flow 8s ease infinite, fadeUp .7s ease backwards; padding:40px 34px; border-radius:20px; margin-bottom:20px;
  display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:16px; box-shadow:0 14px 32px rgba(37,99,235,.25); }
.hero-banner::before, .hero-banner::after { content:""; position:absolute; border-radius:50%; background:rgba(255,255,255,.12); animation:float 8s ease-in-out infinite alternate; }
.hero-banner::before { width:240px; height:240px; right:-40px; top:-110px; }
.hero-banner::after { width:140px; height:140px; left:45%; bottom:-90px; animation-delay:-4s; }
.hero-banner > div { position:relative; z-index:1; animation:slide .9s ease backwards; }
.hero-title { font-size:2.1rem; font-weight:800; margin:0; color:#fff !important; line-height:1.2; }
.hero-sub { color:#dbeafe !important; margin-top:6px; }
.live-pill { display:flex; align-items:center; gap:8px; background:rgba(255,255,255,.16); border:1px solid rgba(255,255,255,.3);
  padding:7px 14px; border-radius:999px; font-size:.8rem; font-weight:600; color:#fff !important; }
.live-dot { width:8px; height:8px; border-radius:50%; background:#34d399; animation:pulseDot 1.4s infinite; }

.kpi-card { background:#fff; border:1px solid #e2e8f0; border-radius:14px; padding:18px; position:relative; overflow:hidden;
  box-shadow:0 4px 14px rgba(15,23,42,.06); transition:transform .25s, box-shadow .25s; animation:fadeUp .7s ease backwards; margin-bottom:8px; }
.kpi-card::after { content:""; position:absolute; inset:0; pointer-events:none;
  background:linear-gradient(105deg,transparent 35%,rgba(37,99,235,.14) 50%,transparent 65%); animation:sweep 3.5s ease-in-out infinite; }
.kpi-card:hover { transform:translateY(-7px) scale(1.02); box-shadow:0 16px 30px rgba(37,99,235,.2); }
.kpi-stripe { position:absolute; top:0; left:0; right:0; height:4px; }
.kpi-label { font-size:.72rem; font-weight:700; text-transform:uppercase; color:#475569 !important; margin-bottom:6px; }
.kpi-value { display:flex; height:1.3em; line-height:1.3em; overflow:hidden; font-size:1.85rem; font-weight:800; color:#0f172a !important; font-variant-numeric:tabular-nums; }
.kpi-value i { font-style:normal; display:flex; flex-direction:column; transform:translateY(calc(var(--n) * -1.3em)); animation:roll 1.6s cubic-bezier(.16,1,.3,1) backwards; }
.kpi-value b { display:block; height:1.3em; color:#0f172a !important; }
.kpi-sub { font-size:.76rem; color:#64748b !important; margin-top:6px; }

div[data-testid="stTabs"] div[role="tablist"] { gap:8px; flex-wrap:wrap; padding:6px 0 12px; border:none !important; }
div[data-testid="stTabs"] button[role="tab"] { background:#fff !important; color:#334155 !important; border:1px solid #e2e8f0 !important;
  border-radius:999px !important; padding:8px 18px !important; font-weight:600 !important; transition:all .25s ease !important; }
div[data-testid="stTabs"] button[role="tab"]:hover { border-color:#2563eb !important; transform:translateY(-3px); }
div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] { background:linear-gradient(135deg,#2563eb,#0ea5e9) !important; border-color:transparent !important; animation:glow 2s infinite; }
div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] * { color:#fff !important; }
div[data-baseweb="tab-highlight"], div[data-baseweb="tab-border"] { display:none !important; }
div[role="tabpanel"] { animation:fadeUp .6s ease backwards; }

.insight-box { background:#eff6ff; border-left:4px solid #2563eb; border-radius:10px; padding:12px 16px; margin:8px 0 14px;
  color:#1e3a8a !important; font-weight:500; animation:slide .8s ease .2s backwards; }
div[data-testid="stPlotlyChart"] { background:#fff; border:1px solid #e2e8f0; border-radius:14px; padding:10px; box-sizing:border-box; overflow:hidden;
  box-shadow:0 4px 14px rgba(15,23,42,.05); transition:transform .25s, box-shadow .25s; animation:fadeUp .8s ease backwards; }
div[data-testid="stPlotlyChart"]:hover { transform:translateY(-5px); box-shadow:0 16px 32px rgba(37,99,235,.16); }
.barlayer .point path { transform-box:fill-box; transform-origin:bottom; animation:grow 1.3s cubic-bezier(.16,1,.3,1) backwards; }
.scatterlayer path.js-line { animation:draw 2s ease backwards; }
.scatterlayer .points, .heatmaplayer, .annotation { animation:fade 1.8s ease backwards; }
.pielayer .slice { animation:fade .9s ease backwards; }
.pielayer .slice:nth-child(2) { animation-delay:.3s; }
.pielayer .slice:nth-child(3) { animation-delay:.6s; }
div[data-testid="stDataFrame"] { animation:fadeUp .9s ease .2s backwards; }
div[data-testid="stDownloadButton"] button { background:linear-gradient(135deg,#2563eb,#0ea5e9) !important; border:none !important; transition:transform .2s; animation:glow 2.2s infinite; }
div[data-testid="stDownloadButton"] button * { color:#fff !important; font-weight:600; }
div[data-testid="stDownloadButton"] button:hover { transform:translateY(-3px) scale(1.03); }

@media (max-width:768px) {
  .hero-banner { padding:22px 20px; } .hero-title { font-size:1.45rem; } .kpi-value { font-size:1.55rem; }
  div[data-testid="stTabs"] button[role="tab"] { padding:6px 12px !important; font-size:.78rem !important; }
}
@media (prefers-reduced-motion:reduce) { *, *::before, *::after { animation:none !important; transition:none !important; } }
/* ===== 3D neon dark theme (overrides) ===== */
:root { color-scheme:dark; }
.stApp { background:linear-gradient(160deg,#050816,#0b1120) !important; animation:none; color:#f8fafc !important; }
.stApp::before, .stApp::after { content:""; position:fixed; inset:0; pointer-events:none; z-index:0; }
.stApp::before { background-image:linear-gradient(rgba(0,245,255,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(0,245,255,.06) 1px,transparent 1px);
  background-size:44px 44px; animation:gridmove 8s linear infinite; }
.stApp::after { background:radial-gradient(circle at 15% 20%,rgba(0,245,255,.16),transparent 28%),radial-gradient(circle at 85% 30%,rgba(139,92,246,.2),transparent 30%),
  radial-gradient(circle at 55% 90%,rgba(236,72,153,.14),transparent 30%); animation:drift 14s ease-in-out infinite alternate; }
@keyframes gridmove { to { background-position:44px 44px; } }
@keyframes drift { to { transform:translate(5%,-4%) scale(1.12); } }
header[data-testid="stHeader"] { background:transparent !important; }
.block-container { position:relative; z-index:1; }
.stApp p, .stApp label, .stApp label *, div[data-testid="stCaptionContainer"] * { color:#cbd5e1 !important; }

.hero-banner, .kpi-card, div[data-testid="stPlotlyChart"], .insight-box, div[data-testid="stDataFrame"] {
  background:rgba(15,23,42,.66) !important; border:1px solid rgba(148,163,184,.22); backdrop-filter:blur(18px); -webkit-backdrop-filter:blur(18px);
  box-shadow:0 18px 40px rgba(0,0,0,.45), inset 0 1px 0 rgba(255,255,255,.08); }
.hero-banner { border:2px solid transparent; background:linear-gradient(#0b1328,#0b1328) padding-box,
  linear-gradient(90deg,#00f5ff,#8b5cf6,#ec4899,#00f5ff) border-box !important; background-size:300% 100% !important; animation:flow 6s linear infinite, fadeUp .7s ease backwards; }
.hero-title { background:linear-gradient(90deg,#fff,#00f5ff); -webkit-background-clip:text; background-clip:text; color:transparent !important; }
.hero-sub { color:#cbd5e1 !important; }
.live-pill, .live-pill * { color:#f8fafc !important; }
.live-pill { border-color:#34d399; box-shadow:0 0 18px rgba(52,211,153,.45); text-transform:uppercase; }

.kpi-card:hover { transform:perspective(900px) translateY(-8px) rotateX(4deg); box-shadow:0 24px 44px rgba(0,0,0,.55), 0 0 26px rgba(0,245,255,.28); }
.kpi-stripe { box-shadow:0 0 16px 2px currentColor; }
.kpi-label, .kpi-sub { color:#cbd5e1 !important; }
.kpi-value, .kpi-value b { color:#f8fafc !important; }

section[data-testid="stSidebar"] { background:rgba(8,13,30,.82) !important; backdrop-filter:blur(18px); border-right:1px solid rgba(0,245,255,.22); }
section[data-testid="stSidebar"] span[data-baseweb="tag"] { background:linear-gradient(135deg,#155e75,#5b21b6) !important; box-shadow:0 0 10px rgba(0,245,255,.45); }
div[data-baseweb="popover"] ul { background:#0b1120 !important; }
div[data-baseweb="popover"] li { color:#f8fafc !important; }
div[data-testid="stTabs"] button[role="tab"] { background:rgba(15,23,42,.8) !important; color:#cbd5e1 !important; border-color:rgba(148,163,184,.3) !important; }
div[data-testid="stTabs"] button[role="tab"]:hover { border-color:#00f5ff !important; box-shadow:0 0 14px rgba(0,245,255,.35); }
div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] { background:linear-gradient(135deg,#0e7490,#7c3aed) !important; box-shadow:0 0 20px rgba(0,245,255,.45); }
.insight-box { color:#f8fafc !important; border-left:4px solid #00f5ff; box-shadow:-6px 0 18px -4px rgba(0,245,255,.55); }
div[data-testid="stPlotlyChart"]:hover { box-shadow:0 22px 44px rgba(0,0,0,.55), 0 0 24px rgba(139,92,246,.35); }

@media (max-width:768px) {
  div[data-testid="stHorizontalBlock"] { flex-wrap:wrap; }
  div[data-testid="stColumn"] { min-width:100% !important; }
  .hero-banner, .kpi-card, div[data-testid="stPlotlyChart"] { backdrop-filter:blur(8px); }
}
@media (prefers-reduced-motion:reduce) { *, *::before, *::after { animation:none !important; transition:none !important; } .kpi-card:hover { transform:none; } }
/* ===== Sidebar, tabs and chart fit (current Streamlit markup) ===== */
section[data-testid="stSidebar"] { background:linear-gradient(180deg,#070c1d,#0d1430) !important; }
section[data-testid="stSidebar"] h2 { font-size:1.35rem; padding-bottom:10px; border-bottom:2px solid; border-image:linear-gradient(90deg,#00f5ff,#8b5cf6,transparent) 1; }
section[data-testid="stSidebar"] div[data-testid="stMultiSelect"] { background:rgba(148,163,184,.07); border:1px solid rgba(148,163,184,.18); border-radius:14px; padding:12px; }
section[data-testid="stSidebar"] div[data-testid="stWidgetLabel"] p { text-transform:uppercase; font-size:.72rem; font-weight:700; color:#67e8f9 !important; }
div[data-testid="stMultiSelect"] div[role="group"][data-rac], div[data-testid="stMultiSelect"] div[data-baseweb="select"] > div {
  background:#0a1022 !important; border:1px solid rgba(103,232,249,.25) !important; border-radius:10px !important; }
div[data-testid="stMultiSelect"] div[role="group"], div[data-testid="stMultiSelectTagsContainer"] { max-height:none !important; height:auto !important; }
section[data-testid="stSidebar"] span[data-tag], section[data-testid="stSidebar"] span[data-baseweb="tag"] {
  background:rgba(34,211,238,.1) !important; border:1px solid rgba(34,211,238,.45) !important; border-radius:999px !important; box-shadow:none; }
div[data-testid="stMultiSelect"] input { color:#f8fafc !important; }
div[role="listbox"] { background:#0b1120 !important; } div[role="option"], div[role="option"] * { color:#f8fafc !important; }
div[data-testid="stTab"] { background:rgba(15,23,42,.8); border:1px solid rgba(148,163,184,.3); border-radius:999px; padding:6px 16px; margin-right:6px; height:auto; transition:all .25s; }
div[data-testid="stTab"]:hover { border-color:#00f5ff; transform:translateY(-3px); }
div[data-testid="stTab"][aria-selected="true"] { background:linear-gradient(135deg,#0e7490,#7c3aed); box-shadow:0 0 20px rgba(0,245,255,.45); }
div[data-testid="stTab"] p { color:#f8fafc !important; font-weight:600; }
.react-aria-SelectionIndicator { display:none !important; }
div[data-testid="stPlotlyChart"] { padding:0 !important; }
iframe[title="st.iframe"], div[data-testid="stIFrame"] iframe, iframe[data-testid="stIFrame"] { border:1px solid rgba(103,232,249,.25) !important; border-radius:16px; background:#0c1327; box-shadow:0 18px 40px rgba(0,0,0,.45); }
</style>
""", unsafe_allow_html=True)

DATA_PATH = Path("data/processed/cleaned_employee_survey.csv")
SALARY_COLORS = {"low": "#fb7185", "medium": "#a78bfa", "high": "#34d399"}


@st.cache_data
def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    df.columns = df.columns.str.strip()
    return df


def style_fig(fig, height=390):
    fig.update_layout(
        template="plotly_dark", height=height, margin=dict(l=20, r=20, t=54, b=24),
        font=dict(family="Segoe UI, Roboto, sans-serif", color="#cbd5e1", size=12),
        title=dict(font=dict(size=15, color="#f8fafc"), x=0.01),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        hoverlabel=dict(bgcolor="#0b1120", font_color="#f8fafc", bordercolor="#00f5ff"),
        transition=dict(duration=500, easing="cubic-in-out"),
    )
    grid = dict(gridcolor="rgba(148,163,184,.18)", griddash="dash", linecolor="rgba(148,163,184,.3)")
    fig.update_xaxes(**grid)
    fig.update_yaxes(**grid)
    try:
        fig.update_layout(barcornerradius=8)  # needs plotly 5.19+
    except ValueError:
        pass
    return fig


def show(column, fig, height=390):
    column.plotly_chart(style_fig(fig, height), use_container_width=True, theme=None)


def show_3d(column, fig, grow=False):
    """3D chart that slowly swings on its own; drag to rotate, hover for values."""
    fig.update_layout(
        template="plotly_dark", height=470, margin=dict(l=0, r=0, t=50, b=0),
        paper_bgcolor="#0c1327", font=dict(color="#cbd5e1"), title_font=dict(color="#f8fafc", size=15), title_x=0.03,
        hoverlabel=dict(bgcolor="#0b1120", font_color="#f8fafc", bordercolor="#00f5ff"), showlegend=True,
        legend=dict(orientation="h", y=0.02),
    )
    script = """
    var g = document.getElementById('{plot_id}');
    if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      var t = 0, busy = false, full = GROW ? g.data.map(function (d) { return Array.from(d.z); }) : [];
      var grow = GROW, k = grow ? 0 : 1;
      g.addEventListener('mouseenter', function () { busy = true; });
      g.addEventListener('mouseleave', function () { busy = false; });
      g.addEventListener('touchstart', function () { busy = true; });
      setInterval(function () {
        if (!g.offsetWidth) return;
        if (k < 1) {
          k = Math.min(1, k + 0.04);
          var e = 1 - Math.pow(1 - k, 3);
          Plotly.restyle(g, {z: full.map(function (z) { return z.map(function (v) { return v * e; }); })});
        }
        if (busy) return;
        t += 0.015;
        var a = -2.2 + Math.sin(t) * 0.55;
        Plotly.relayout(g, {'scene.camera.eye': {x: 2.2 * Math.cos(a), y: 2.2 * Math.sin(a), z: 0.9}});
      }, 60);
    }
    """.replace("GROW", "true" if grow else "false")
    html = fig.to_html(include_plotlyjs="cdn", post_script=script, config={"displaylogo": False, "responsive": True})
    html = "<style>body{margin:0;background:#0c1327}</style>" + html
    with column:
        if hasattr(st, "iframe"):
            st.iframe(html, height=480)
        else:
            st.components.v1.html(html, height=480)


def bars_3d(data):
    """Solid 3D columns: average satisfaction for each project count."""
    colors = ["#818cf8", "#00f5ff", "#22d3ee", "#34d399", "#a78bfa", "#ec4899", "#fb7185"]
    fig = go.Figure()
    for i, row in enumerate(data.itertuples()):
        x, v = row.number_project, row.satisfaction_level
        x0, x1 = x - 0.32, x + 0.32
        fig.add_trace(go.Mesh3d(
            x=[x0, x1, x1, x0, x0, x1, x1, x0], y=[0, 0, 1, 1, 0, 0, 1, 1], z=[0, 0, 0, 0, v, v, v, v],
            alphahull=0, color=colors[i % len(colors)], flatshading=True, name=f"{x} projects",
            hovertemplate=f"{x} projects<br>Satisfaction {v:.2f}<br>{row.average_montly_hours:.0f} hrs/month<extra></extra>",
        ))
    fig.update_layout(title="Avg Satisfaction by Project Count (3D)", scene=dict(
        xaxis_title="Projects", yaxis=dict(visible=False), zaxis=dict(title="Satisfaction", range=[0, 1]),
        aspectratio=dict(x=1.5, y=0.45, z=0.9)))
    return fig


def rolling(value: str) -> str:
    """Odometer-style digits that roll up to the value (pure CSS)."""
    digits = "".join(f"<b>{d}</b>" for d in range(10))
    return "".join(f'<i style="--n:{c}">{digits}</i>' if c.isdigit() else f"<span>{c}</span>" for c in value)


def kpi_card(label, value, sub, gradient, delay) -> str:
    # One line, so Markdown never treats indented HTML as a code block
    return (f'<div class="kpi-card" style="animation-delay:{delay}s">'
            f'<div class="kpi-stripe" style="background:{gradient};color:{gradient}"></div><div class="kpi-label">{label}</div>'
            f'<div class="kpi-value" role="img" aria-label="{value}">{rolling(value)}</div>'
            f'<div class="kpi-sub">{sub}</div></div>')


def insight(text, icon="💡", title="Key Insight"):
    st.markdown(f'<div class="insight-box">{icon} <strong>{title}:</strong> {text}</div>', unsafe_allow_html=True)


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
filtered = df[df["dept"].isin(selected_depts) & df["salary"].isin(selected_salaries)]

if filtered.empty:
    st.warning("Selected filters matched 0 employees. Please select at least one department and salary band.")
    st.stop()

st.sidebar.markdown(
    f'<div class="sidebar-badge">Showing <strong>{len(filtered):,}</strong> of <strong>{len(df):,}</strong> '
    f'employees ({len(filtered) / len(df):.1%})</div>', unsafe_allow_html=True)

# ---------- HERO ----------
st.markdown(
    '<div class="hero-banner"><div><div class="hero-title">Employee Career Survey Analysis</div>'
    '<div class="hero-sub">Interactive HR Analytics — Satisfaction, Workload, Promotions, Salary Trends &amp; Retention Risk</div></div>'
    f'<div class="live-pill"><span class="live-dot"></span> Live HR Analytics &bull; {len(filtered):,} Records</div></div>',
    unsafe_allow_html=True)

# ---------- KPI ROW ----------
cards = [
    ("Total Employees", f"{len(filtered):,}", "Filtered headcount", "#00f5ff"),
    ("Avg Satisfaction", f"{filtered['satisfaction_level'].mean():.2f}", "Scale: 0.00 – 1.00", "#34d399"),
    ("Avg Evaluation", f"{filtered['last_evaluation'].mean():.2f}", "Performance rating", "#8b5cf6"),
    ("Promotion Rate (5 Yrs)", f"{filtered['promotion_last_5years'].mean() * 100:.2f}%", "Promoted employees", "#f59e0b"),
    ("Avg Monthly Hours", f"{filtered['average_montly_hours'].mean():.2f}", "Average workload", "#ec4899"),
]
for i, (col, card) in enumerate(zip(st.columns(5), cards), 1):
    col.markdown(kpi_card(*card, delay=i * 0.08), unsafe_allow_html=True)

# ---------- TABS ----------
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🏢 Department Overview", "💰 Salary & Tenure", "⚡ Workload & Burnout",
    "🔥 Correlation Heatmap", "🎯 Unpromoted Top Performers"])

with tab1:
    dept_sat = (filtered.groupby("dept", as_index=False)["satisfaction_level"].mean()
                .sort_values("satisfaction_level", ascending=False))
    best, low = dept_sat.iloc[0], dept_sat.iloc[-1]
    insight(f'Highest satisfaction is in <strong>{best["dept"]}</strong> ({best["satisfaction_level"]:.3f}), '
            f'while <strong>{low["dept"]}</strong> is lowest ({low["satisfaction_level"]:.3f}).')
    c1, c2 = st.columns(2)
    dept_cnt = filtered["dept"].value_counts().reset_index()
    dept_cnt.columns = ["dept", "count"]
    fig = px.bar(dept_cnt, x="dept", y="count", color="count", color_continuous_scale=["#0891b2", "#00f5ff"], title="Employees by Department")
    fig.update_layout(coloraxis_showscale=False)
    show(c1, fig)
    fig = px.bar(dept_sat, x="dept", y="satisfaction_level", color="satisfaction_level",
                 color_continuous_scale=["#6d28d9", "#a78bfa"], title="Average Satisfaction by Department")
    fig.update_layout(coloraxis_showscale=False)
    show(c2, fig)

with tab2:
    shares = filtered["salary"].value_counts(normalize=True)
    insight(f"The largest salary band is <strong>{shares.idxmax().title()}</strong>, representing "
            f"<strong>{shares.max():.1%}</strong> of the selected workforce.")
    c1, c2 = st.columns(2)
    fig = px.pie(filtered, names="salary", hole=0.52, title="Employee Distribution by Salary Band",
                 color="salary", color_discrete_map=SALARY_COLORS)
    fig.update_traces(textposition="inside", textinfo="percent+label")
    show(c1, fig)
    tenure = filtered.groupby("time_spend_company", as_index=False)[["satisfaction_level", "last_evaluation"]].mean()
    fig = px.line(tenure, x="time_spend_company", y=["satisfaction_level", "last_evaluation"], markers=True,
                  title="Satisfaction & Evaluation Trend by Tenure", color_discrete_sequence=["#00f5ff", "#34d399"])
    fig.update_layout(hovermode="x unified", legend_title_text="Metric")
    show(c2, fig)

with tab3:
    proj = filtered.groupby("number_project", as_index=False)[["satisfaction_level", "average_montly_hours"]].mean()
    peak = proj.loc[proj["satisfaction_level"].idxmax()]
    insight(f'Satisfaction peaks at <strong>{int(peak["number_project"])} projects</strong> '
            f'({peak["satisfaction_level"]:.3f} avg score, {peak["average_montly_hours"]:.1f} hrs/month).')
    c1, c2 = st.columns(2)
    show_3d(c1, bars_3d(proj), grow=True)
    sample = filtered.sample(min(1500, len(filtered)), random_state=42)
    fig = px.scatter_3d(sample, x="average_montly_hours", y="number_project", z="satisfaction_level",
                        color="salary", color_discrete_map=SALARY_COLORS, category_orders={"salary": salary_order},
                        opacity=0.75, title="Hours, Projects and Satisfaction (3D Sample)",
                        labels={"average_montly_hours": "Monthly hours", "number_project": "Projects",
                                "satisfaction_level": "Satisfaction"})
    fig.update_traces(marker=dict(size=3.5))
    show_3d(c2, fig)

with tab4:
    insight("Darker blue cells show stronger negative relationships and darker red cells stronger positive ones.")
    corr_cols = ["satisfaction_level", "last_evaluation", "number_project", "average_montly_hours",
                 "time_spend_company", "Work_accident", "promotion_last_5years"]
    fig = px.imshow(filtered[corr_cols].corr().round(2), text_auto=True, color_continuous_scale="RdBu_r",
                    zmin=-1, zmax=1, title="Feature Correlation Heatmap")
    show(st, fig, height=480)

with tab5:
    watch = filtered[
        (filtered["last_evaluation"] >= 0.85)
        & (filtered["time_spend_company"] >= 3)
        & (filtered["promotion_last_5years"] == 0)
    ].sort_values(["last_evaluation", "satisfaction_level"], ascending=[False, True])
    insight(f"Found <strong>{len(watch):,}</strong> high-performing employees (evaluation &ge; 0.85, tenure &ge; 3 yrs) "
            "with no promotion in the last 5 years.", icon="🎯", title="Retention Alert")
    st.dataframe(watch.head(50), use_container_width=True)
    st.download_button("⬇ Download Watchlist CSV", data=watch.to_csv(index=False).encode("utf-8"),
                       file_name="unpromoted_top_performers.csv", mime="text/csv")