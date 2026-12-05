import plotly.express as px
import streamlit as st

from db import load_shipments_data
from theme import THEME_PALETTE, apply_custom_theme, style_plotly_fig

st.set_page_config(
    page_title="Logistics Lead-Time & Distribution Intelligence",
    page_icon="🚚",
    layout="wide",
)
apply_custom_theme()

st.title("🚚 Dashboard Intelijen Logistik & Lead Time Pengiriman")
st.caption("Sektor Logistik | Sumber Data Terstruktur: Supabase (PostgreSQL)")

try:
    df = load_shipments_data()
except Exception as exc:
    st.error(f"Gagal terhubung ke Supabase: {exc}")
    st.stop()

if df.empty:
    st.warning("Tabel `logistics_shipments` kosong.")
    st.stop()

# ==========================================
# SIDEBAR: 5 FILTER WAJIB (TAHUN HANYA ANGKA TAHUN)
# ==========================================
st.sidebar.header("🎛️ Filter Data")

years_available = sorted(df["order_year"].unique().tolist())
selected_years = st.sidebar.multiselect(
    "Tahun (Order Year)",
    options=years_available,
    default=years_available,
)

regions_available = sorted(df["region"].unique().tolist())
selected_regions = st.sidebar.multiselect(
    "Region",
    options=regions_available,
    default=regions_available,
)

states_pool = df[df["region"].isin(selected_regions)] if selected_regions else df
states_available = sorted(states_pool["state"].unique().tolist())
selected_states = st.sidebar.multiselect(
    "State",
    options=states_available,
    default=[],
    help="Kosongkan untuk menampilkan seluruh State pada Region terpilih.",
)

cities_pool = states_pool[states_pool["state"].isin(selected_states)] if selected_states else states_pool
cities_available = sorted(cities_pool["city"].unique().tolist())
selected_cities = st.sidebar.multiselect(
    "City",
    options=cities_available,
    default=[],
    help="Kosongkan untuk menampilkan seluruh City pada cakupan terpilih.",
)

categories_available = sorted(df["category"].unique().tolist())
selected_categories = st.sidebar.multiselect(
    "Category",
    options=categories_available,
    default=categories_available,
)

# Terapkan filter
filtered = df.copy()
if selected_years:
    filtered = filtered[filtered["order_year"].isin(selected_years)]
if selected_regions:
    filtered = filtered[filtered["region"].isin(selected_regions)]
if selected_states:
    filtered = filtered[filtered["state"].isin(selected_states)]
if selected_cities:
    filtered = filtered[filtered["city"].isin(selected_cities)]
if selected_categories:
    filtered = filtered[filtered["category"].isin(selected_categories)]

if filtered.empty:
    st.info("Tidak ada data pengiriman yang cocok dengan kombinasi filter saat ini.")
    st.stop()

# ==========================================
# RINGKASAN KPI UTAMA
# ==========================================
avg_lead = filtered["lead_time_days"].mean()
total_shipments = len(filtered)
total_sales = filtered["sales"].sum()
total_profit = filtered["profit"].sum()

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(
        f'<div class="kpi-card"><div class="kpi-label">Rata-rata Lead Time</div><div class="kpi-value">{avg_lead:.2f} hari</div></div>',
        unsafe_allow_html=True,
    )
with k2:
    st.markdown(
        f'<div class="kpi-card"><div class="kpi-label">Total Pengiriman</div><div class="kpi-value">{total_shipments:,}</div></div>',
        unsafe_allow_html=True,
    )
with k3:
    st.markdown(
        f'<div class="kpi-card"><div class="kpi-label">Total Nilai Kiriman (Sales)</div><div class="kpi-value">${total_sales:,.0f}</div></div>',
        unsafe_allow_html=True,
    )
with k4:
    st.markdown(
        f'<div class="kpi-card"><div class="kpi-label">Total Profit</div><div class="kpi-value">${total_profit:,.0f}</div></div>',
        unsafe_allow_html=True,
    )

# ==========================================
# GRAFIK 1 & 2: TIME-SERIES (TAHUN) + CHOROPLETH MAP
# ==========================================
col1, col2 = st.columns(2)

with col1:
    ts_df = (
        filtered.groupby(["order_year", "ship_mode"], as_index=False)
        .agg(avg_lead_time=("lead_time_days", "mean"), shipments=("row_id", "count"))
    )
    fig_ts = px.line(
        ts_df,
        x="order_year",
        y="avg_lead_time",
        color="ship_mode",
        markers=True,
        color_discrete_sequence=THEME_PALETTE["discrete_colors"],
        hover_data={"shipments": ":,", "avg_lead_time": ":.2f"},
    )
    fig_ts.update_xaxes(dtick=1, tickformat="d")
    style_plotly_fig(
        fig_ts,
        "Standard Class Konsisten ~5 Hari, Same Day ~0 Hari Lintas Tahun",
        xaxis_title="Tahun (Order Year)",
        yaxis_title="Rata-rata Lead Time (Hari)",
    )
    st.plotly_chart(fig_ts, use_container_width=True)
    st.markdown(
        '<div class="insight-box"><b>Interpretasi:</b> Pola durasi pengiriman per moda relatif stabil antar tahun; selisih waktu tunggu paling dipengaruhi pemilihan moda layanan (<i>Same Day</i> vs <i>Standard Class</i>).</div>',
        unsafe_allow_html=True,
    )

with col2:
    state_abbrev = {
        "Alabama": "AL", "Arizona": "AZ", "Arkansas": "AR", "California": "CA",
        "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE", "Florida": "FL",
        "Georgia": "GA", "Idaho": "ID", "Illinois": "IL", "Indiana": "IN",
        "Iowa": "IA", "Kansas": "KS", "Kentucky": "KY", "Louisiana": "LA",
        "Maine": "ME", "Maryland": "MD", "Massachusetts": "MA", "Michigan": "MI",
        "Minnesota": "MN", "Mississippi": "MS", "Missouri": "MO", "Montana": "MT",
        "Nebraska": "NE", "Nevada": "NV", "New Hampshire": "NH", "New Jersey": "NJ",
        "New Mexico": "NM", "New York": "NY", "North Carolina": "NC", "North Dakota": "ND",
        "Ohio": "OH", "Oklahoma": "OK", "Oregon": "OR", "Pennsylvania": "PA",
        "Rhode Island": "RI", "South Carolina": "SC", "South Dakota": "SD",
        "Tennessee": "TN", "Texas": "TX", "Utah": "UT", "Vermont": "VT",
        "Virginia": "VA", "Washington": "WA", "West Virginia": "WV", "Wisconsin": "WI",
        "Wyoming": "WY",
    }
    state_df = filtered.groupby("state", as_index=False).agg(
        avg_lead_time=("lead_time_days", "mean"),
        shipments=("row_id", "count"),
        sales=("sales", "sum"),
    )
    state_df["state_code"] = state_df["state"].map(state_abbrev)
    state_df = state_df.dropna(subset=["state_code"])

    fig_map = px.choropleth(
        state_df,
        locations="state_code",
        locationmode="USA-states",
        color="avg_lead_time",
        scope="usa",
        hover_name="state",
        hover_data={"avg_lead_time": ":.2f", "shipments": ":,", "sales": ":,.0f"},
        color_continuous_scale=THEME_PALETTE["sequential_scale"],
    )
    style_plotly_fig(
        fig_map,
        "Variasi Rata-rata Lead Time Antar Negara Bagian pada Cakupan Terpilih",
        is_geo=True,
    )
    st.plotly_chart(fig_map, use_container_width=True)
    st.markdown(
        '<div class="insight-box"><b>Interpretasi:</b> Peta menyoroti negara bagian dengan rata-rata lead time lebih tinggi untuk membantu prioritas evaluasi rute dan penjadwalan armada.</div>',
        unsafe_allow_html=True,
    )

# ==========================================
# GRAFIK 3 & 4: GROUPED BAR + TREEMAP
# ==========================================
col3, col4 = st.columns(2)

with col3:
    cat_mode_df = filtered.groupby(["category", "ship_mode"], as_index=False).agg(
        avg_lead_time=("lead_time_days", "mean"),
        shipments=("row_id", "count"),
    )
    fig_bar = px.bar(
        cat_mode_df,
        x="category",
        y="avg_lead_time",
        color="ship_mode",
        barmode="group",
        color_discrete_sequence=THEME_PALETTE["discrete_colors"],
        hover_data={"shipments": ":,", "avg_lead_time": ":.2f"},
    )
    style_plotly_fig(
        fig_bar,
        "Lead Time per Kategori Produk Lebih Dipengaruhi Moda daripada Jenis Barang",
        xaxis_title="Kategori Produk",
        yaxis_title="Rata-rata Lead Time (Hari)",
    )
    st.plotly_chart(fig_bar, use_container_width=True)
    st.markdown(
        '<div class="insight-box"><b>Interpretasi:</b> Di seluruh kategori (Furniture, Office Supplies, Technology), urutan durasi kirim mengikuti moda pengiriman yang digunakan.</div>',
        unsafe_allow_html=True,
    )

with col4:
    tree_df = filtered.groupby(["region", "state", "category"], as_index=False).agg(
        sales=("sales", "sum"),
        avg_lead_time=("lead_time_days", "mean"),
    )
    fig_tree = px.treemap(
        tree_df,
        path=["region", "state", "category"],
        values="sales",
        color="avg_lead_time",
        color_continuous_scale=THEME_PALETTE["sequential_scale"],
        hover_data={"sales": ":,.0f", "avg_lead_time": ":.2f"},
    )
    style_plotly_fig(
        fig_tree,
        "Hierarki Nilai Pengiriman (Sales) & Lead Time per Region dan State",
    )
    st.plotly_chart(fig_tree, use_container_width=True)
    st.markdown(
        '<div class="insight-box"><b>Interpretasi:</b> Ukuran blok menunjukkan kontribusi nilai pengiriman (Sales), sementara warna membantu mengidentifikasi simpul wilayah dengan lead time lebih panjang.</div>',
        unsafe_allow_html=True,
    )

# ==========================================
# GRAFIK 5 & 6: BOX PLOT + SCATTER PLOT
# ==========================================
col5, col6 = st.columns(2)

with col5:
    fig_box = px.box(
        filtered,
        x="ship_mode",
        y="lead_time_days",
        color="ship_mode",
        points="outliers",
        color_discrete_sequence=THEME_PALETTE["discrete_colors"],
    )
    style_plotly_fig(
        fig_box,
        "Sebaran & Outlier Lead Time Jelas Terpisah Antar Moda Pengiriman",
        xaxis_title="Moda Pengiriman (Ship Mode)",
        yaxis_title="Lead Time (Hari)",
    )
    st.plotly_chart(fig_box, use_container_width=True)
    st.markdown(
        '<div class="insight-box"><b>Interpretasi:</b> Box plot memperlihatkan median, rentang interkuartil (IQR), dan titik ekstrem (outlier) pada tiap moda pengiriman.</div>',
        unsafe_allow_html=True,
    )

with col6:
    fig_scatter = px.scatter(
        filtered,
        x="sales",
        y="profit",
        color="category",
        size="quantity",
        hover_data=["city", "state", "ship_mode", "lead_time_days"],
        color_discrete_sequence=THEME_PALETTE["discrete_colors"],
    )
    style_plotly_fig(
        fig_scatter,
        "Kiriman Bernilai Besar Tidak Selalu Menghasilkan Profit Positif",
        xaxis_title="Nilai Pengiriman / Sales ($)",
        yaxis_title="Profit ($)",
    )
    st.plotly_chart(fig_scatter, use_container_width=True)
    st.markdown(
        '<div class="insight-box"><b>Interpretasi:</b> Beberapa transaksi bernilai tinggi mengalami kerugian (profit negatif), sehingga evaluasi efisiensi biaya/diskon perlu diperhatikan bersama volume pengiriman.</div>',
        unsafe_allow_html=True,
    )