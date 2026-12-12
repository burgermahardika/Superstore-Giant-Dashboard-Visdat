import plotly.express as px
import streamlit as st

from db import load_shipments_data
from theme import (
    PLOTLY_CONFIG,
    SVG_ICONS,
    THEME_PALETTE,
    apply_custom_theme,
    card_container,
    render_card_header,
    render_card_note,
    render_kpi_card,
    style_plotly_fig,
)

st.set_page_config(
    page_title="Superstore Logistic | Dashboard",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="collapsed",
)
apply_custom_theme()

try:
    df = load_shipments_data()
except Exception as exc:
    st.error(f"Gagal terhubung ke Supabase: {exc}")
    st.stop()

if df.empty:
    st.warning("Tabel `logistics_shipments` kosong.")
    st.stop()

# ==========================================
# STATE & RESET FILTER
# ==========================================
FILTER_KEYS = ["f_years", "f_regions", "f_states", "f_cities", "f_categories"]
for key in FILTER_KEYS:
    st.session_state.setdefault(key, [])


def reset_filters() -> None:
    for key in FILTER_KEYS:
        st.session_state[key] = []


# ==========================================
# APP HEADER
# ==========================================
year_min, year_max = int(df["order_year"].min()), int(df["order_year"].max())

st.markdown(
    f"""
    <div class="app-shell-header">
        <div class="brand-wrap">
            <div class="brand-mark">{SVG_ICONS["logo"]}</div>
            <div>
                <h1 class="app-title">Dashboard Logistik Superstore</h1>
                <div class="app-sub">Lead Time Pengiriman &amp; Distribusi &middot; Periode {year_min}–{year_max}</div>
            </div>
        </div>
        <div class="header-meta">
            <div class="meta-chip"><span class="live-dot"></span>Supabase PostgreSQL</div>
            <div class="meta-chip">Kelompok 4 - Visdat</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# MENU DROPDOWN FILTER DI ATAS KPI CARD
# ==========================================
with card_container("filter"):
    f1, f2, f3, f4, f5, f6 = st.columns(
        [0.95, 1.05, 1.15, 1.15, 1.1, 0.52],
        gap="small",
        vertical_alignment="bottom",
    )

    years_available = sorted(df["order_year"].unique().tolist())
    with f1:
        selected_years = st.multiselect(
            "Tahun",
            options=years_available,
            key="f_years",
            placeholder="Semua Tahun",
        )

    regions_available = sorted(df["region"].unique().tolist())
    with f2:
        selected_regions = st.multiselect(
            "Region",
            options=regions_available,
            key="f_regions",
            placeholder="Semua Region",
        )

    states_pool = df[df["region"].isin(selected_regions)] if selected_regions else df
    states_available = sorted(states_pool["state"].unique().tolist())
    st.session_state["f_states"] = [
        s for s in st.session_state["f_states"] if s in states_available
    ]
    with f3:
        selected_states = st.multiselect(
            "State",
            options=states_available,
            key="f_states",
            placeholder="Semua State",
        )

    cities_pool = (
        states_pool[states_pool["state"].isin(selected_states)]
        if selected_states
        else states_pool
    )
    cities_available = sorted(cities_pool["city"].unique().tolist())
    st.session_state["f_cities"] = [
        c for c in st.session_state["f_cities"] if c in cities_available
    ]
    with f4:
        selected_cities = st.multiselect(
            "City",
            options=cities_available,
            key="f_cities",
            placeholder="Semua City",
        )

    categories_available = sorted(df["category"].unique().tolist())
    with f5:
        selected_categories = st.multiselect(
            "Kategori",
            options=categories_available,
            key="f_categories",
            placeholder="Semua Kategori",
        )

    with f6:
        st.button("Reset", on_click=reset_filters, use_container_width=True)

# Terapkan filter (kosong = tampilkan semua)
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
    st.info("Tidak ada data pengiriman yang cocok dengan kombinasi filter saat ini. Klik Reset untuk kembali.")
    st.stop()

st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)

# ==========================================
# KPI SUMMARY CARDS
# ==========================================
avg_lead = filtered["lead_time_days"].mean()
median_lead = filtered["lead_time_days"].median()
p90_lead = filtered["lead_time_days"].quantile(0.9)

total_shipments = len(filtered)
unique_orders = filtered["order_id"].nunique()
share_pct = (total_shipments / len(df)) * 100

total_sales = filtered["sales"].sum()
avg_sales = filtered["sales"].mean()

total_profit = filtered["profit"].sum()
profit_margin = (total_profit / total_sales * 100) if total_sales else 0.0

k1, k2, k3, k4 = st.columns(4, gap="medium")
with k1:
    render_kpi_card(
        label="Rata-rata Lead Time",
        value=f"{avg_lead:.2f} hari",
        badge_text=f"Median {median_lead:.0f} hr",
        sub_text=f"P90 {p90_lead:.0f} hari",
        icon_key="clock",
        accent_color=THEME_PALETTE["accent_gold"],
        badge_type="gold",
        progress_pct=(avg_lead / 7.0) * 100,
    )
with k2:
    render_kpi_card(
        label="Total Pengiriman",
        value=f"{total_shipments:,}",
        badge_text=f"{share_pct:.1f}% cakupan",
        sub_text=f"{unique_orders:,} order unik",
        icon_key="box",
        accent_color=THEME_PALETTE["accent_blue"],
        badge_type="blue",
        progress_pct=share_pct,
    )
with k3:
    render_kpi_card(
        label="Total Nilai Kiriman",
        value=f"${total_sales:,.0f}",
        badge_text=f"${avg_sales:,.0f} / item",
        sub_text="Rata-rata transaksi",
        icon_key="wallet",
        accent_color=THEME_PALETTE["accent_gold"],
        badge_type="gold",
        progress_pct=min(100.0, (total_sales / max(df["sales"].sum(), 1)) * 100),
    )
with k4:
    render_kpi_card(
        label="Total Profit",
        value=f"${total_profit:,.0f}",
        badge_text=f"Margin {profit_margin:.1f}%",
        sub_text="Terhadap total sales",
        icon_key="trend",
        accent_color=THEME_PALETTE["accent_emerald"] if profit_margin >= 0 else THEME_PALETTE["accent_coral"],
        badge_type="pos" if profit_margin >= 0 else "neg",
        progress_pct=min(100.0, max(6.0, abs(profit_margin) * 3)),
    )

st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)

# ==========================================
# NAVIGATION TABS
# ==========================================
tab_overview, tab_table = st.tabs(["Ringkasan Analitik", "Peringkat Wilayah & Data"])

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

with tab_overview:
    # ROW 1: CHOROPLETH MAP (58%) + TIME SERIES (42%)
    r1_l, r1_r = st.columns([1.38, 1], gap="medium")

    with r1_l:
        with card_container("map"):
            state_df = filtered.groupby("state", as_index=False).agg(
                avg_lead_time=("lead_time_days", "mean"),
                shipments=("row_id", "count"),
                sales=("sales", "sum"),
            )
            state_df["state_code"] = state_df["state"].map(state_abbrev)
            state_df = state_df.dropna(subset=["state_code"])

            map_pill = ""
            if len(state_df) >= 1:
                slowest = state_df.loc[state_df["avg_lead_time"].idxmax()]
                map_pill = f"Terlama: {slowest['state']} ({slowest['avg_lead_time']:.1f} hr)"

            render_card_header(
                "Sebaran Rata-rata Lead Time Antar Negara Bagian",
                "Pemetaan durasi kirim per wilayah untuk prioritas evaluasi rute",
                pill=map_pill,
            )

            fig_map = px.choropleth(
                state_df,
                locations="state_code",
                locationmode="USA-states",
                color="avg_lead_time",
                scope="usa",
                hover_name="state",
                hover_data={"avg_lead_time": ":.2f", "shipments": ":,", "sales": ":,.0f"},
                color_continuous_scale=THEME_PALETTE["sequential_scale"],
                labels={"avg_lead_time": "Hari"},
            )
            fig_map.update_traces(marker_line_color="#1A1B1F", marker_line_width=0.9)
            fig_map.update_coloraxes(
                colorbar=dict(
                    thickness=9,
                    len=0.72,
                    title=dict(text="Hari", font=dict(size=10.5, color="#B4B9C4")),
                    tickfont=dict(size=10, color="#7F8594"),
                )
            )
            style_plotly_fig(fig_map, height=340, is_geo=True, show_legend=False)
            st.plotly_chart(fig_map, use_container_width=True, config=PLOTLY_CONFIG)
            render_card_note(
                "Gradasi dari hijau-teal ke emas dan terakota menyoroti negara bagian dengan rata-rata waktu tunggu paling tinggi."
            )

    with r1_r:
        with card_container("ts"):
            render_card_header(
                "Tren Lead Time per Moda Lintas Tahun",
                "Konsistensi SLA tiap tingkat layanan pengiriman",
            )
            ts_df = filtered.groupby(["order_year", "ship_mode"], as_index=False).agg(
                avg_lead_time=("lead_time_days", "mean"),
                shipments=("row_id", "count"),
            )
            fig_ts = px.line(
                ts_df,
                x="order_year",
                y="avg_lead_time",
                color="ship_mode",
                markers=True,
                line_shape="spline",
                color_discrete_sequence=THEME_PALETTE["discrete_colors"],
                hover_data={"shipments": ":,", "avg_lead_time": ":.2f"},
            )
            fig_ts.update_traces(
                line=dict(width=2.6, smoothing=0.8),
                marker=dict(size=7.5, line=dict(width=1.8, color="#1A1B1F")),
            )
            fig_ts.update_xaxes(dtick=1, tickformat="d")
            style_plotly_fig(
                fig_ts,
                xaxis_title="Tahun",
                yaxis_title="Rata-rata Lead Time (Hari)",
                height=340,
            )
            st.plotly_chart(fig_ts, use_container_width=True, config=PLOTLY_CONFIG)
            render_card_note(
                "Standard Class bertahan di ~5 hari dan Same Day mendekati 0 hari secara konsisten di seluruh tahun."
            )

    st.markdown("<div style='height: 14px;'></div>", unsafe_allow_html=True)

    # ROW 2: GROUPED BAR (42%) + TREEMAP (58%)
    r2_l, r2_r = st.columns([1, 1.38], gap="medium")

    with r2_l:
        with card_container("bar"):
            render_card_header(
                "Lead Time per Kategori & Moda",
                "Perbandingan durasi kirim antar lini produk",
            )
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
            fig_bar.update_traces(marker_line_width=0, marker_cornerradius=6)
            fig_bar.update_layout(bargap=0.24, bargroupgap=0.10)
            style_plotly_fig(
                fig_bar,
                xaxis_title="Kategori Produk",
                yaxis_title="Rata-rata Lead Time (Hari)",
                height=325,
            )
            st.plotly_chart(fig_bar, use_container_width=True, config=PLOTLY_CONFIG)
            render_card_note(
                "Selisih waktu tunggu jauh lebih dipengaruhi moda layanan ketimbang jenis barang yang dikirim."
            )

    with r2_r:
        with card_container("tree"):
            render_card_header(
                "Hierarki Nilai Kiriman (Sales) & Lead Time",
                "Proporsi kontribusi sales per Region, State, dan Kategori",
            )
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
                labels={"avg_lead_time": "Hari"},
            )
            fig_tree.update_traces(
                marker=dict(cornerradius=3, line=dict(width=1.3, color="#1A1B1F")),
                tiling=dict(pad=2),
                root_color="rgba(0,0,0,0)",
                textfont=dict(color="#F3F4F6"),
            )
            fig_tree.update_coloraxes(
                colorbar=dict(
                    thickness=9,
                    len=0.75,
                    title=dict(text="Hari", font=dict(size=10.5, color="#B4B9C4")),
                    tickfont=dict(size=10, color="#7F8594"),
                )
            )
            style_plotly_fig(fig_tree, height=325, show_legend=False)
            fig_tree.update_layout(margin=dict(l=2, r=2, t=6, b=2))
            st.plotly_chart(fig_tree, use_container_width=True, config=PLOTLY_CONFIG)
            render_card_note(
                "Luas blok mencerminkan porsi nilai pengiriman (Sales), sementara warna hangat menandai wilayah dengan lead time lebih panjang."
            )

    st.markdown("<div style='height: 14px;'></div>", unsafe_allow_html=True)

    # ROW 3: BOX PLOT (44%) + SCATTER (56%)
    r3_l, r3_r = st.columns([1, 1.28], gap="medium")

    with r3_l:
        with card_container("box"):
            render_card_header(
                "Sebaran & Outlier Lead Time per Moda",
                "Median, rentang interkuartil (IQR), dan titik ekstrem",
            )
            fig_box = px.box(
                filtered,
                x="ship_mode",
                y="lead_time_days",
                color="ship_mode",
                points="outliers",
                color_discrete_sequence=THEME_PALETTE["discrete_colors"],
            )
            fig_box.update_traces(marker=dict(size=5, opacity=0.65), line=dict(width=1.7))
            style_plotly_fig(
                fig_box,
                xaxis_title="Moda Pengiriman",
                yaxis_title="Lead Time (Hari)",
                height=315,
                show_legend=False,
            )
            st.plotly_chart(fig_box, use_container_width=True, config=PLOTLY_CONFIG)
            render_card_note(
                "Sebaran durasi terpisah tegas antar moda layanan dengan pola outlier yang terkendali."
            )

    with r3_r:
        with card_container("scatter"):
            loss_orders = int((filtered["profit"] < 0).sum())
            render_card_header(
                "Hubungan Nilai Kiriman (Sales) & Profitabilitas",
                "Deteksi transaksi bernilai tinggi dengan profit negatif",
                pill=f"{loss_orders:,} transaksi rugi",
            )
            fig_scatter = px.scatter(
                filtered,
                x="sales",
                y="profit",
                color="category",
                size="quantity",
                opacity=0.72,
                hover_data=["city", "state", "ship_mode", "lead_time_days"],
                color_discrete_sequence=THEME_PALETTE["discrete_colors"],
            )
            fig_scatter.update_traces(marker=dict(line=dict(width=0.6, color="#1A1B1F")))
            fig_scatter.add_hline(
                y=0,
                line_dash="dot",
                line_color="#7F8594",
                line_width=1.2,
                annotation_text="Batas Profit 0",
                annotation_position="bottom right",
                annotation_font=dict(size=10, color="#7F8594"),
            )
            style_plotly_fig(
                fig_scatter,
                xaxis_title="Nilai Kiriman / Sales ($)",
                yaxis_title="Profit ($)",
                height=315,
            )
            st.plotly_chart(fig_scatter, use_container_width=True, config=PLOTLY_CONFIG)
            render_card_note(
                "Sejumlah kiriman bernilai besar berada di bawah garis profit nol—indikasi perlunya evaluasi struktur diskon dan biaya distribusi."
            )

with tab_table:
    t_l, t_r = st.columns([1.2, 1], gap="medium")

    with t_l:
        with card_container("tbl_state"):
            render_card_header(
                "Peringkat Lead Time per State",
                "Diurutkan dari rata-rata durasi kirim terlama",
            )
            state_tbl = (
                filtered.groupby(["region", "state"], as_index=False)
                .agg(
                    shipments=("row_id", "count"),
                    avg_lead=("lead_time_days", "mean"),
                    sales=("sales", "sum"),
                    profit=("profit", "sum"),
                )
                .sort_values("avg_lead", ascending=False)
            )
            st.dataframe(
                state_tbl,
                use_container_width=True,
                hide_index=True,
                height=440,
                column_config={
                    "region": st.column_config.TextColumn("Region"),
                    "state": st.column_config.TextColumn("State"),
                    "shipments": st.column_config.NumberColumn("Kiriman", format="%d"),
                    "avg_lead": st.column_config.ProgressColumn(
                        "Avg Lead Time (Hari)",
                        format="%.2f hr",
                        min_value=0,
                        max_value=7,
                    ),
                    "sales": st.column_config.NumberColumn("Sales", format="$%,.0f"),
                    "profit": st.column_config.NumberColumn("Profit", format="$%,.0f"),
                },
            )

    with t_r:
        with card_container("tbl_mode"):
            render_card_header(
                "Ringkasan SLA per Moda Pengiriman",
                "Perbandingan rata-rata, median, dan kontribusi finansial",
            )
            mode_tbl = (
                filtered.groupby("ship_mode", as_index=False)
                .agg(
                    shipments=("row_id", "count"),
                    avg_lead=("lead_time_days", "mean"),
                    median_lead=("lead_time_days", "median"),
                    sales=("sales", "sum"),
                    profit=("profit", "sum"),
                )
                .sort_values("avg_lead")
            )
            st.dataframe(
                mode_tbl,
                use_container_width=True,
                hide_index=True,
                height=190,
                column_config={
                    "ship_mode": st.column_config.TextColumn("Moda"),
                    "shipments": st.column_config.NumberColumn("Kiriman", format="%d"),
                    "avg_lead": st.column_config.NumberColumn("Avg (Hr)", format="%.2f"),
                    "median_lead": st.column_config.NumberColumn("Median", format="%.0f"),
                    "sales": st.column_config.NumberColumn("Sales", format="$%,.0f"),
                    "profit": st.column_config.NumberColumn("Profit", format="$%,.0f"),
                },
            )

            st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
            render_card_header(
                "Sampel Pengiriman Terbaru",
                "15 catatan terakhir sesuai cakupan filter",
            )
            sample_cols = ["order_date", "ship_mode", "state", "category", "lead_time_days", "sales", "profit"]
            sample_df = filtered[sample_cols].sort_values("order_date", ascending=False).head(15).copy()
            sample_df["order_date"] = sample_df["order_date"].dt.strftime("%Y-%m-%d")
            st.dataframe(
                sample_df,
                use_container_width=True,
                hide_index=True,
                height=215,
                column_config={
                    "order_date": "Tanggal",
                    "ship_mode": "Moda",
                    "state": "State",
                    "category": "Kategori",
                    "lead_time_days": st.column_config.NumberColumn("Lead (Hr)", format="%d"),
                    "sales": st.column_config.NumberColumn("Sales", format="$%,.0f"),
                    "profit": st.column_config.NumberColumn("Profit", format="$%,.0f"),
                },
            )