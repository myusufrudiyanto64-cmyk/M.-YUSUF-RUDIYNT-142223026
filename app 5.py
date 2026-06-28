import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime

# ── PAGE CONFIG ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Crane Maintenance Dashboard",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CUSTOM CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@400;600;700&display=swap');

  html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

  /* Background */
  .stApp { background: #0f1117; }
  section[data-testid="stSidebar"] { background: #161b22; border-right: 1px solid #30363d; }

  /* Hide default Streamlit header */
  #MainMenu, header, footer { visibility: hidden; }

  /* METRIC CARDS */
  .metric-card {
    background: linear-gradient(135deg, #1c2333 0%, #161b22 100%);
    border: 1px solid #30363d;
    border-radius: 12px;
    padding: 20px 24px;
    position: relative;
    overflow: hidden;
  }
  .metric-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
  }
  .metric-card.blue::before  { background: linear-gradient(90deg, #58a6ff, #1f6feb); }
  .metric-card.green::before { background: linear-gradient(90deg, #3fb950, #238636); }
  .metric-card.amber::before { background: linear-gradient(90deg, #d29922, #9e6a03); }
  .metric-card.red::before   { background: linear-gradient(90deg, #f85149, #b91c1c); }
  .metric-card .label {
    font-size: 11px; font-weight: 600; letter-spacing: 0.08em;
    text-transform: uppercase; color: #8b949e; margin-bottom: 6px;
  }
  .metric-card .value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 32px; font-weight: 700; color: #e6edf3; line-height: 1.1;
  }
  .metric-card .sub {
    font-size: 12px; color: #8b949e; margin-top: 4px;
  }
  .metric-card .badge {
    display: inline-block; padding: 2px 8px; border-radius: 12px;
    font-size: 11px; font-weight: 600; margin-top: 6px;
  }
  .badge-up   { background: #1a3a27; color: #3fb950; }
  .badge-down { background: #3d1515; color: #f85149; }

  /* SECTION HEADER */
  .section-header {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 18px; font-weight: 700; color: #e6edf3;
    margin: 28px 0 16px; letter-spacing: -0.02em;
  }
  .section-header span {
    display: inline-block; width: 4px; height: 18px;
    background: #58a6ff; border-radius: 2px;
    margin-right: 10px; vertical-align: middle;
  }

  /* STATUS BADGES */
  .badge-selesai { background:#1a3a27; color:#3fb950; padding:3px 10px; border-radius:10px; font-size:12px; font-weight:600; }
  .badge-pending { background:#332a00; color:#d29922; padding:3px 10px; border-radius:10px; font-size:12px; font-weight:600; }
  .badge-kritis  { background:#3d1515; color:#f85149; padding:3px 10px; border-radius:10px; font-size:12px; font-weight:600; }
  .badge-rendah  { background:#162032; color:#58a6ff; padding:3px 10px; border-radius:10px; font-size:12px; font-weight:600; }
  .badge-aman    { background:#1a3a27; color:#3fb950; padding:3px 10px; border-radius:10px; font-size:12px; font-weight:600; }

  /* ALERT BOX */
  .alert-box {
    background: #1f1208; border: 1px solid #9e6a03;
    border-left: 4px solid #d29922; border-radius: 8px;
    padding: 14px 18px; margin: 8px 0;
  }
  .alert-box.red {
    background: #1a0a0a; border-color: #b91c1c; border-left-color: #f85149;
  }
  .alert-box h4 { color: #d29922; font-size: 13px; font-weight: 600; margin:0 0 4px; }
  .alert-box.red h4 { color: #f85149; }
  .alert-box p  { color: #8b949e; font-size: 12px; margin: 0; }

  /* CRANE STATUS PILLS */
  .crane-pill {
    display: flex; align-items: center; gap: 10px;
    background: #161b22; border: 1px solid #30363d;
    border-radius: 10px; padding: 12px 16px; margin: 6px 0;
  }
  .crane-dot { width:10px; height:10px; border-radius:50%; flex-shrink:0; }
  .crane-dot.green { background:#3fb950; box-shadow:0 0 6px #3fb950; }
  .crane-dot.amber { background:#d29922; box-shadow:0 0 6px #d29922; }
  .crane-pill .crane-name { font-weight:600; color:#e6edf3; font-size:13px; }
  .crane-pill .crane-stat { font-size:11px; color:#8b949e; margin-left:auto; }

  /* TABLE STYLING */
  .dataframe { background: #161b22 !important; color: #e6edf3 !important; }
  .stDataFrame { border-radius: 10px; overflow: hidden; }

  /* Sidebar labels */
  .css-1d391kg { color: #e6edf3; }
  label { color: #8b949e !important; font-size: 13px !important; }

  /* Tab styling */
  .stTabs [data-baseweb="tab-list"] {
    background: #161b22; border-radius: 10px; padding: 4px;
    border: 1px solid #30363d; gap: 2px;
  }
  .stTabs [data-baseweb="tab"] {
    background: transparent; color: #8b949e;
    border-radius: 8px; font-weight: 500; font-size: 13px;
  }
  .stTabs [aria-selected="true"] {
    background: #1f6feb !important; color: #fff !important;
  }

  /* Plotly chart background */
  .js-plotly-plot .plotly .bg { fill: transparent !important; }
</style>
""", unsafe_allow_html=True)


# ── DATA LOADING ───────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    xls = pd.ExcelFile("data_maintenance_dashboard.xlsx")
    bd  = pd.read_excel(xls, "Breakdown Log")
    oee = pd.read_excel(xls, "OEE & Produksi")
    sp  = pd.read_excel(xls, "Spare Parts")
    mt  = pd.read_excel(xls, "MTBF & MTTR")

    bd["Tanggal"] = pd.to_datetime(bd["Tanggal"])
    bd["Bulan_Num"] = bd["Tanggal"].dt.month

    month_order = ["January","February","March","April","May","June",
                   "July","August","September","October","November","December"]
    oee["Bulan_Sort"] = oee["Bulan"].str.split().str[0].apply(
        lambda x: month_order.index(x) if x in month_order else 99
    )
    oee = oee.sort_values("Bulan_Sort")
    return bd, oee, sp, mt

bd, oee, sp, mt = load_data()

# ── PLOTLY THEME ───────────────────────────────────────────────────────────────
CHART_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter", color="#8b949e", size=12),
    margin=dict(l=10, r=10, t=40, b=10),
    legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(size=11)),
    xaxis=dict(gridcolor="#21262d", linecolor="#30363d", tickcolor="#30363d", zerolinecolor="#21262d"),
    yaxis=dict(gridcolor="#21262d", linecolor="#30363d", tickcolor="#30363d", zerolinecolor="#21262d"),
)
COLORS = {
    "blue":  "#58a6ff", "green": "#3fb950", "amber": "#d29922",
    "red":   "#f85149", "purple":"#a371f7", "teal":  "#39d353",
    "cranes": ["#58a6ff","#3fb950","#d29922","#f85149","#a371f7"],
}

# ── SIDEBAR ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding:16px 0 24px">
      <div style="font-family:'Space Grotesk',sans-serif;font-size:20px;font-weight:700;color:#e6edf3;">
        🏗️ CraneMaint
      </div>
      <div style="font-size:11px;color:#8b949e;margin-top:4px;letter-spacing:0.05em;">
        MAINTENANCE INTELLIGENCE
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("**Filter Data**")
    all_cranes = sorted(bd["Crane ID"].unique())
    sel_cranes = st.multiselect("Crane Unit", all_cranes, default=all_cranes)

    all_cats = sorted(bd["Kategori Kerusakan"].unique())
    sel_cats = st.multiselect("Kategori Kerusakan", all_cats, default=all_cats)

    bulan_list = bd["Bulan"].unique().tolist()
    month_order_full = ["January","February","March","April","May","June",
                        "July","August","September","October","November","December"]
    bulan_sorted = sorted(bulan_list, key=lambda x: month_order_full.index(x) if x in month_order_full else 99)
    sel_bulan = st.multiselect("Bulan", bulan_sorted, default=bulan_sorted)

    st.markdown("---")
    st.markdown("""
    <div style="font-size:11px;color:#8b949e;">
      <div style="margin-bottom:6px;font-weight:600;color:#e6edf3;">Status Crane Hari Ini</div>
    """, unsafe_allow_html=True)

    pending_by_crane = bd[bd["Status"]=="Pending"].groupby("Crane ID").size()
    for crane in all_cranes:
        pending = pending_by_crane.get(crane, 0)
        dot_cls = "amber" if pending > 0 else "green"
        status_txt = f"{pending} pending" if pending > 0 else "Normal"
        st.markdown(f"""
        <div class="crane-pill">
          <div class="crane-dot {dot_cls}"></div>
          <div class="crane-name">{crane}</div>
          <div class="crane-stat">{status_txt}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# ── FILTER DATA ────────────────────────────────────────────────────────────────
fbd = bd[
    bd["Crane ID"].isin(sel_cranes) &
    bd["Kategori Kerusakan"].isin(sel_cats) &
    bd["Bulan"].isin(sel_bulan)
]

# ── PAGE HEADER ────────────────────────────────────────────────────────────────
st.markdown("""
<div style="padding:8px 0 4px">
  <div style="font-family:'Space Grotesk',sans-serif;font-size:28px;font-weight:700;color:#e6edf3;letter-spacing:-0.03em;">
    Crane Maintenance Dashboard
  </div>
  <div style="font-size:13px;color:#8b949e;margin-top:4px;">
    Data historis 2024 · Heavy Crane HC-01 s/d HC-05
  </div>
</div>
<hr style="border-color:#30363d;margin:16px 0 24px">
""", unsafe_allow_html=True)

# ── KPI CARDS ──────────────────────────────────────────────────────────────────
total_bd    = len(fbd)
total_down  = fbd["Total Downtime (Jam)"].sum()
total_biaya = fbd["Biaya Material (Rp)"].sum()
pending_ct  = (fbd["Status"] == "Pending").sum()
avg_oee     = oee["OEE (%)"].mean()

kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)

with kpi1:
    st.markdown(f"""
    <div class="metric-card blue">
      <div class="label">Total Breakdown</div>
      <div class="value">{total_bd}</div>
      <div class="sub">kejadian sepanjang 2024</div>
    </div>""", unsafe_allow_html=True)

with kpi2:
    st.markdown(f"""
    <div class="metric-card amber">
      <div class="label">Total Downtime</div>
      <div class="value">{total_down:,.1f}</div>
      <div class="sub">jam operasional hilang</div>
    </div>""", unsafe_allow_html=True)

with kpi3:
    biaya_m = total_biaya / 1_000_000
    st.markdown(f"""
    <div class="metric-card red">
      <div class="label">Biaya Material</div>
      <div class="value">Rp {biaya_m:,.1f}M</div>
      <div class="sub">total pengeluaran spare part</div>
    </div>""", unsafe_allow_html=True)

with kpi4:
    st.markdown(f"""
    <div class="metric-card {'red' if pending_ct > 5 else 'amber'}">
      <div class="label">Pending Repairs</div>
      <div class="value">{pending_ct}</div>
      <div class="sub">menunggu penyelesaian</div>
    </div>""", unsafe_allow_html=True)

with kpi5:
    oee_color = "green" if avg_oee >= 85 else "amber"
    st.markdown(f"""
    <div class="metric-card {oee_color}">
      <div class="label">Rata-rata OEE</div>
      <div class="value">{avg_oee:.1f}%</div>
      <div class="sub">Overall Equipment Effectiveness</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── TABS ───────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "📊  Overview & Tren",
    "🔧  Analisis Breakdown",
    "📈  OEE & Produksi",
    "🗄️  Spare Parts & MTBF",
])

# ══════════════════════════════════════════════════════════════════════════════
# TAB 1 — OVERVIEW & TREN
# ══════════════════════════════════════════════════════════════════════════════
with tab1:
    # Alerts
    kritis_parts = sp[sp["Status Stok"] == "Kritis"]
    if not kritis_parts.empty:
        for _, row in kritis_parts.iterrows():
            st.markdown(f"""
            <div class="alert-box red">
              <h4>⚠️ STOK KRITIS — {row['Nama Part']}</h4>
              <p>Stok tersisa: {row['Stok (Unit)']} unit (minimum: {row['Stok Minimum']}). Supplier: {row['Supplier']} · Lead time: {row['Lead Time (Hari)']} hari</p>
            </div>""", unsafe_allow_html=True)

    rendah_parts = sp[sp["Status Stok"] == "Rendah"]
    if not rendah_parts.empty:
        names = ", ".join(rendah_parts["Nama Part"].tolist())
        st.markdown(f"""
        <div class="alert-box">
          <h4>⚡ Stok Hampir Habis</h4>
          <p>{names} — segera lakukan pemesanan ulang</p>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2 = st.columns([3, 2])

    with c1:
        st.markdown('<div class="section-header"><span></span>Tren Breakdown per Bulan</div>', unsafe_allow_html=True)
        monthly = (fbd.groupby("Bulan")
                   .agg(count=("ID","count"), downtime=("Total Downtime (Jam)","sum"))
                   .reindex([m for m in month_order_full if m in fbd["Bulan"].unique()])
                   .reset_index())

        fig = make_subplots(specs=[[{"secondary_y": True}]])
        fig.add_trace(go.Bar(
            x=monthly["Bulan"], y=monthly["count"],
            name="Jumlah Breakdown", marker_color=COLORS["blue"],
            opacity=0.85, marker_line_width=0,
        ), secondary_y=False)
        fig.add_trace(go.Scatter(
            x=monthly["Bulan"], y=monthly["downtime"],
            name="Total Downtime (Jam)", mode="lines+markers",
            line=dict(color=COLORS["amber"], width=2.5),
            marker=dict(size=7, color=COLORS["amber"]),
        ), secondary_y=True)
        fig.update_layout(**CHART_LAYOUT, height=320,
                          yaxis_title="Jumlah Breakdown",
                          yaxis2_title="Downtime (Jam)",
                          legend=dict(orientation="h", y=1.12, x=0))
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.markdown('<div class="section-header"><span></span>Distribusi per Crane</div>', unsafe_allow_html=True)
        crane_ct = fbd["Crane ID"].value_counts().reset_index()
        crane_ct.columns = ["Crane ID", "Count"]
        fig2 = go.Figure(go.Pie(
            labels=crane_ct["Crane ID"], values=crane_ct["Count"],
            hole=0.55,
            marker=dict(colors=COLORS["cranes"], line=dict(color="#0f1117", width=2)),
            textinfo="label+percent", textfont_size=12,
        ))
        fig2.add_annotation(text=f"<b>{crane_ct['Count'].sum()}</b><br><span style='font-size:11px'>Total</span>",
                            showarrow=False, font_size=18, font_color="#e6edf3")
        fig2.update_layout(**CHART_LAYOUT, height=320, showlegend=False)
        st.plotly_chart(fig2, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.markdown('<div class="section-header"><span></span>Biaya per Crane (Rp Juta)</div>', unsafe_allow_html=True)
        biaya_crane = (fbd.groupby("Crane ID")["Biaya Material (Rp)"]
                       .sum().div(1_000_000).reset_index()
                       .sort_values("Biaya Material (Rp)", ascending=True))
        fig3 = go.Figure(go.Bar(
            y=biaya_crane["Crane ID"], x=biaya_crane["Biaya Material (Rp)"],
            orientation="h", marker_color=COLORS["red"], opacity=0.85,
            marker_line_width=0,
            text=biaya_crane["Biaya Material (Rp)"].round(1).astype(str) + "M",
            textposition="outside", textfont=dict(size=11, color="#8b949e"),
        ))
        fig3.update_layout(**CHART_LAYOUT, height=260, xaxis_title="Rp Juta")
        st.plotly_chart(fig3, use_container_width=True)

    with c4:
        st.markdown('<div class="section-header"><span></span>Tingkat Keparahan</div>', unsafe_allow_html=True)
        sev = fbd["Tingkat Keparahan"].value_counts().reset_index()
        sev.columns = ["Keparahan","Count"]
        sev_color = {"Tinggi": COLORS["red"], "Sedang": COLORS["amber"], "Rendah": COLORS["blue"]}
        colors_sev = [sev_color.get(k, "#8b949e") for k in sev["Keparahan"]]
        fig4 = go.Figure(go.Bar(
            x=sev["Keparahan"], y=sev["Count"],
            marker_color=colors_sev, marker_line_width=0,
            text=sev["Count"], textposition="outside",
            textfont=dict(size=12, color="#e6edf3"),
        ))
        fig4.update_layout(**CHART_LAYOUT, height=260, showlegend=False)
        st.plotly_chart(fig4, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# TAB 2 — ANALISIS BREAKDOWN
# ══════════════════════════════════════════════════════════════════════════════
with tab2:
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="section-header"><span></span>Komponen Paling Sering Rusak</div>', unsafe_allow_html=True)
        top_komp = fbd["Komponen"].value_counts().head(10).reset_index()
        top_komp.columns = ["Komponen","Count"]
        fig = go.Figure(go.Bar(
            y=top_komp["Komponen"], x=top_komp["Count"],
            orientation="h", marker_color=COLORS["blue"],
            opacity=0.85, marker_line_width=0,
            text=top_komp["Count"], textposition="outside",
            textfont=dict(size=11, color="#8b949e"),
        ))
        fig.update_layout(**CHART_LAYOUT, height=360, xaxis_title="Jumlah Breakdown")
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.markdown('<div class="section-header"><span></span>Kategori Kerusakan vs Downtime</div>', unsafe_allow_html=True)
        kat_dt = (fbd.groupby("Kategori Kerusakan")
                  .agg(count=("ID","count"), downtime=("Total Downtime (Jam)","sum"))
                  .reset_index())
        fig2 = go.Figure()
        fig2.add_trace(go.Bar(x=kat_dt["Kategori Kerusakan"], y=kat_dt["count"],
                              name="Jumlah", marker_color=COLORS["purple"], opacity=0.85))
        fig2.add_trace(go.Bar(x=kat_dt["Kategori Kerusakan"], y=kat_dt["downtime"],
                              name="Downtime (Jam)", marker_color=COLORS["amber"], opacity=0.85))
        fig2.update_layout(**CHART_LAYOUT, height=360, barmode="group",
                           legend=dict(orientation="h", y=1.08))
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown('<div class="section-header"><span></span>Heatmap Breakdown per Crane × Bulan</div>', unsafe_allow_html=True)
    pivot = (fbd.groupby(["Crane ID","Bulan"])["ID"]
             .count().unstack(fill_value=0)
             .reindex(columns=[m for m in month_order_full if m in fbd["Bulan"].unique()]))
    fig3 = go.Figure(go.Heatmap(
        z=pivot.values, x=pivot.columns.tolist(), y=pivot.index.tolist(),
        colorscale=[[0,"#161b22"],[0.3,"#1f4a8c"],[0.7,"#1f6feb"],[1,"#58a6ff"]],
        text=pivot.values, texttemplate="%{text}",
        hovertemplate="Crane: %{y}<br>Bulan: %{x}<br>Breakdown: %{z}<extra></extra>",
        showscale=True, colorbar=dict(thickness=12, tickfont=dict(size=10)),
    ))
    fig3.update_layout(**CHART_LAYOUT, height=220)
    st.plotly_chart(fig3, use_container_width=True)

    st.markdown('<div class="section-header"><span></span>Log Breakdown Detail</div>', unsafe_allow_html=True)

    # Render search + status filter
    col_s, col_st, col_sev = st.columns([3,2,2])
    with col_s:
        search = st.text_input("Cari ID / Komponen / Teknisi", placeholder="Ketik untuk mencari...")
    with col_st:
        status_filter = st.selectbox("Status", ["Semua","Selesai","Pending"])
    with col_sev:
        sev_filter = st.selectbox("Tingkat Keparahan", ["Semua","Tinggi","Sedang","Rendah"])

    tbl = fbd.copy()
    if search:
        mask = (tbl["ID"].str.contains(search, case=False) |
                tbl["Komponen"].str.contains(search, case=False) |
                tbl["Teknisi"].str.contains(search, case=False))
        tbl = tbl[mask]
    if status_filter != "Semua":
        tbl = tbl[tbl["Status"] == status_filter]
    if sev_filter != "Semua":
        tbl = tbl[tbl["Tingkat Keparahan"] == sev_filter]

    display_cols = ["ID","Tanggal","Crane ID","Kategori Kerusakan","Komponen",
                    "Tingkat Keparahan","Jam Perbaikan (Jam)","Total Downtime (Jam)",
                    "Teknisi","Biaya Material (Rp)","Status"]
    tbl_display = tbl[display_cols].copy()
    tbl_display["Tanggal"] = tbl_display["Tanggal"].dt.strftime("%d %b %Y")
    tbl_display["Biaya Material (Rp)"] = tbl_display["Biaya Material (Rp)"].apply(
        lambda x: f"Rp {x:,.0f}")

    st.dataframe(
        tbl_display,
        use_container_width=True,
        height=380,
        hide_index=True,
        column_config={
            "Status": st.column_config.TextColumn("Status", width="small"),
            "Tingkat Keparahan": st.column_config.TextColumn("Keparahan", width="small"),
        }
    )
    st.caption(f"Menampilkan {len(tbl_display)} dari {len(fbd)} record")


# ══════════════════════════════════════════════════════════════════════════════
# TAB 3 — OEE & PRODUKSI
# ══════════════════════════════════════════════════════════════════════════════
with tab3:
    month_labels = oee["Bulan"].str.split().str[0].str[:3]

    # OEE Gauge-style overview
    avg_av   = oee["Availability (%)"].mean()
    avg_perf = oee["Performance (%)"].mean()
    avg_qual = oee["Quality (%)"].mean()
    avg_oee2 = oee["OEE (%)"].mean()

    g1, g2, g3, g4 = st.columns(4)
    for col, label, val, color, target in [
        (g1, "Availability", avg_av,   "#3fb950", 95),
        (g2, "Performance",  avg_perf, "#58a6ff", 90),
        (g3, "Quality",      avg_qual, "#a371f7", 98),
        (g4, "OEE",          avg_oee2, "#d29922", 85),
    ]:
        with col:
            fig_g = go.Figure(go.Indicator(
                mode="gauge+number",
                value=round(val, 1),
                number=dict(suffix="%", font=dict(size=28, color="#e6edf3", family="Space Grotesk")),
                gauge=dict(
                    axis=dict(range=[0,100], tickcolor="#30363d",
                              tickfont=dict(size=10, color="#8b949e")),
                    bar=dict(color=color, thickness=0.3),
                    bgcolor="#161b22",
                    bordercolor="#30363d",
                    steps=[dict(range=[0,target], color="#1c2333"),
                           dict(range=[target,100], color="#1a2a1a")],
                    threshold=dict(line=dict(color=color, width=2), value=target),
                ),
                title=dict(text=f"<b>{label}</b>", font=dict(size=13, color="#8b949e")),
            ))
            fig_g.update_layout(paper_bgcolor="rgba(0,0,0,0)", height=180, margin=dict(l=20,r=20,t=30,b=0))
            col.plotly_chart(fig_g, use_container_width=True)

    c1, c2 = st.columns([3, 2])
    with c1:
        st.markdown('<div class="section-header"><span></span>Tren OEE & Komponen Bulanan</div>', unsafe_allow_html=True)
        fig = go.Figure()
        for metric, color in [
            ("Availability (%)", COLORS["green"]),
            ("Performance (%)", COLORS["blue"]),
            ("Quality (%)",     COLORS["purple"]),
            ("OEE (%)",         COLORS["amber"]),
        ]:
            fig.add_trace(go.Scatter(
                x=month_labels, y=oee[metric],
                name=metric.replace(" (%)",""), mode="lines+markers",
                line=dict(color=color, width=2),
                marker=dict(size=6, color=color),
            ))
        fig.add_hline(y=85, line_dash="dot", line_color="#f85149",
                      annotation_text="OEE Target 85%", annotation_font_size=10)
        fig.update_layout(**CHART_LAYOUT, height=340,
                          legend=dict(orientation="h", y=1.12))
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.markdown('<div class="section-header"><span></span>Produksi & Downtime</div>', unsafe_allow_html=True)
        fig2 = make_subplots(specs=[[{"secondary_y":True}]])
        fig2.add_trace(go.Bar(
            x=month_labels, y=oee["Total Produksi (Unit)"],
            name="Produksi (Unit)", marker_color=COLORS["blue"], opacity=0.7,
        ), secondary_y=False)
        fig2.add_trace(go.Scatter(
            x=month_labels, y=oee["Total Downtime (Jam)"],
            name="Downtime (Jam)", mode="lines+markers",
            line=dict(color=COLORS["red"], width=2),
        ), secondary_y=True)
        fig2.update_layout(**CHART_LAYOUT, height=340,
                           legend=dict(orientation="h", y=1.12))
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown('<div class="section-header"><span></span>Biaya Maintenance vs OEE</div>', unsafe_allow_html=True)
    fig3 = go.Figure()
    fig3.add_trace(go.Scatter(
        x=oee["Biaya Maintenance (Rp)"].div(1_000_000),
        y=oee["OEE (%)"],
        mode="markers+text",
        text=month_labels,
        textposition="top center",
        marker=dict(
            size=oee["Total Downtime (Jam)"].apply(lambda x: max(x/3, 8)),
            color=oee["OEE (%)"],
            colorscale=[[0,"#f85149"],[0.5,"#d29922"],[1,"#3fb950"]],
            showscale=True,
            colorbar=dict(title="OEE%", thickness=12),
            line=dict(color="#0f1117", width=1),
        ),
        hovertemplate="<b>%{text}</b><br>Biaya: Rp %{x:.1f}M<br>OEE: %{y:.1f}%<extra></extra>",
    ))
    fig3.update_layout(**CHART_LAYOUT, height=350,
                       xaxis_title="Biaya Maintenance (Rp Juta)",
                       yaxis_title="OEE (%)")
    st.plotly_chart(fig3, use_container_width=True)

    st.markdown('<div class="section-header"><span></span>Data Produksi Lengkap</div>', unsafe_allow_html=True)
    oee_display = oee.drop(columns=["Bulan_Sort"], errors="ignore").copy()
    oee_display["Biaya Maintenance (Rp)"] = oee_display["Biaya Maintenance (Rp)"].apply(
        lambda x: f"Rp {x:,.0f}")
    st.dataframe(oee_display, use_container_width=True, hide_index=True, height=300)


# ══════════════════════════════════════════════════════════════════════════════
# TAB 4 — SPARE PARTS & MTBF
# ══════════════════════════════════════════════════════════════════════════════
with tab4:
    c1, c2 = st.columns([3, 2])

    with c1:
        st.markdown('<div class="section-header"><span></span>Status Stok Spare Parts</div>', unsafe_allow_html=True)
        sp_display = sp[["Kode Part","Nama Part","Kategori","Brand","Stok (Unit)",
                         "Stok Minimum","Status Stok","Harga Satuan (Rp)","Supplier","Lead Time (Hari)"]].copy()

        def color_status(val):
            if val == "Kritis": return "background-color:#3d1515;color:#f85149;font-weight:600"
            elif val == "Rendah": return "background-color:#332a00;color:#d29922;font-weight:600"
            else: return "background-color:#1a3a27;color:#3fb950;font-weight:600"

        sp_display["Harga Satuan (Rp)"] = sp_display["Harga Satuan (Rp)"].apply(
            lambda x: f"Rp {x:,.0f}")
        st.dataframe(sp_display, use_container_width=True, height=420, hide_index=True)

    with c2:
        st.markdown('<div class="section-header"><span></span>Distribusi Status Stok</div>', unsafe_allow_html=True)
        stok_ct = sp["Status Stok"].value_counts().reset_index()
        stok_ct.columns = ["Status","Count"]
        stok_colors = {"Aman": COLORS["green"], "Rendah": COLORS["amber"], "Kritis": COLORS["red"]}
        fig = go.Figure(go.Pie(
            labels=stok_ct["Status"], values=stok_ct["Count"], hole=0.6,
            marker=dict(colors=[stok_colors.get(s, "#8b949e") for s in stok_ct["Status"]],
                        line=dict(color="#0f1117", width=2)),
            textinfo="label+value", textfont_size=13,
        ))
        fig.update_layout(**CHART_LAYOUT, height=260, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

        st.markdown('<div class="section-header"><span></span>Stok vs Minimum per Part</div>', unsafe_allow_html=True)
        fig2 = go.Figure()
        fig2.add_trace(go.Bar(
            y=sp["Kode Part"], x=sp["Stok (Unit)"],
            name="Stok Aktual", orientation="h",
            marker_color=COLORS["blue"], opacity=0.8,
        ))
        fig2.add_trace(go.Bar(
            y=sp["Kode Part"], x=sp["Stok Minimum"],
            name="Stok Minimum", orientation="h",
            marker_color=COLORS["red"], opacity=0.5,
        ))
        fig2.update_layout(**CHART_LAYOUT, height=500,
                           barmode="overlay",
                           legend=dict(orientation="h", y=1.05),
                           xaxis_title="Unit")
        st.plotly_chart(fig2, use_container_width=True)

    # MTBF / MTTR section
    st.markdown('<div class="section-header"><span></span>MTBF & MTTR per Crane</div>', unsafe_allow_html=True)
    m1, m2 = st.columns(2)

    with m1:
        fig3 = go.Figure()
        fig3.add_trace(go.Bar(
            x=mt["Crane ID"], y=mt["MTBF (Jam)"],
            name="MTBF (Jam)", marker_color=COLORS["green"],
            opacity=0.85, marker_line_width=0,
            text=mt["MTBF (Jam)"].round(1), textposition="outside",
        ))
        fig3.update_layout(**CHART_LAYOUT, height=300,
                           title=dict(text="Mean Time Between Failures (Jam)",
                                      font=dict(size=13, color="#8b949e")),
                           yaxis_title="Jam", showlegend=False)
        st.plotly_chart(fig3, use_container_width=True)

    with m2:
        fig4 = go.Figure()
        fig4.add_trace(go.Bar(
            x=mt["Crane ID"], y=mt["MTTR (Jam)"],
            name="MTTR (Jam)", marker_color=COLORS["amber"],
            opacity=0.85, marker_line_width=0,
            text=mt["MTTR (Jam)"].round(1), textposition="outside",
        ))
        fig4.update_layout(**CHART_LAYOUT, height=300,
                           title=dict(text="Mean Time To Repair (Jam)",
                                      font=dict(size=13, color="#8b949e")),
                           yaxis_title="Jam", showlegend=False)
        st.plotly_chart(fig4, use_container_width=True)

    st.markdown('<div class="section-header"><span></span>Ringkasan Keandalan Crane</div>', unsafe_allow_html=True)
    mt_disp = mt[mt["Crane ID"] != "TOTAL"].copy()
    mt_disp["Availability (%)"] = (mt_disp["MTBF (Jam)"] /
                                   (mt_disp["MTBF (Jam)"] + mt_disp["MTTR (Jam)"]) * 100).round(1)
    st.dataframe(mt_disp, use_container_width=True, hide_index=True, height=250)
