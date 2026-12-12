import streamlit as st

THEME_PALETTE = {
    "bg_main": "#111215",
    "bg_card": "#1A1B1F",
    "bg_elevated": "#22242A",
    "border": "#272930",
    "border_strong": "#343741",
    "text_primary": "#F3F4F6",
    "text_secondary": "#B4B9C4",
    "text_muted": "#7F8594",
    "accent_gold": "#D6A854",
    "accent_emerald": "#4EA885",
    "accent_blue": "#5E8FC4",
    "accent_coral": "#C97067",
    # 5 warna harmonis (berwarna tapi tetap kalem di latar gelap)
    "discrete_colors": ["#D6A854", "#4EA885", "#5E8FC4", "#C97067", "#9583C4"],
    # Gradasi multi-nada tenang untuk Peta AS & Treemap
    "sequential_scale": ["#232834", "#2F5E62", "#4EA885", "#D6A854", "#C97067"],
}

PLOTLY_CONFIG = {
    "displayModeBar": "hover",
    "displaylogo": False,
    "modeBarButtonsToRemove": ["lasso2d", "select2d", "autoScale2d", "zoomIn2d", "zoomOut2d"],
}

SVG_ICONS = {
    "clock": """<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><polyline points="12 7 12 12 15.5 14"/></svg>""",
    "box": """<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/></svg>""",
    "wallet": """<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="20" height="14" rx="2"/><line x1="2" y1="10" x2="22" y2="10"/></svg>""",
    "trend": """<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/></svg>""",
    "logo": """<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#111215" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5"/><path d="M2 12l10 5 10-5"/></svg>""",
}


def card_container(key: str):
    """Container kartu tanpa border kaku bawaan Streamlit."""
    try:
        return st.container(border=False, key=f"card_{key}")
    except TypeError:
        return st.container(border=True)


def apply_custom_theme() -> None:
    st.markdown(
        f"""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

            :root {{
                color-scheme: dark !important;
            }}

            html, body, [class*="css"] {{
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
                color: {THEME_PALETTE["text_primary"]} !important;
            }}

            /* Matikan semua garis focus/outline browser yang tiba-tiba muncul saat interaksi */
            [data-testid="stAppViewContainer"] *:focus,
            [data-testid="stAppViewContainer"] *:focus-visible {{
                outline: none !important;
            }}

            /* Background berdimensi: ambient spotlight lembut + dot-grid tipis */
            .stApp {{
                background-color: {THEME_PALETTE["bg_main"]} !important;
                background-image:
                    radial-gradient(ellipse 68% 45% at 10% -4%, rgba(214, 168, 84, 0.11) 0%, transparent 62%),
                    radial-gradient(ellipse 58% 42% at 92% 6%, rgba(78, 168, 133, 0.09) 0%, transparent 60%),
                    radial-gradient(ellipse 52% 45% at 50% 104%, rgba(94, 143, 196, 0.08) 0%, transparent 66%),
                    radial-gradient(rgba(255, 255, 255, 0.045) 1px, transparent 1px) !important;
                background-size: 100% 100%, 100% 100%, 100% 100%, 26px 26px !important;
                background-attachment: fixed !important;
                color: {THEME_PALETTE["text_primary"]} !important;
            }}

            [data-testid="stAppViewContainer"],
            [data-testid="stMain"] {{
                background: transparent !important;
            }}

            /* Hilangkan header & sidebar default Streamlit */
            [data-testid="stHeader"],
            [data-testid="stToolbar"],
            [data-testid="stDecoration"],
            [data-testid="stSidebar"],
            [data-testid="collapsedControl"],
            [data-testid="stSidebarCollapsedControl"],
            footer {{
                display: none !important;
                visibility: hidden !important;
                height: 0 !important;
            }}

            .block-container {{
                padding: 1.6rem 2.3rem 3.2rem 2.3rem !important;
                max-width: 1460px !important;
            }}

            /* Header Atas */
            .app-shell-header {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 14px;
                padding-bottom: 1.15rem;
                margin-bottom: 1.15rem;
                border-bottom: 1px solid rgba(255, 255, 255, 0.07);
            }}
            .brand-wrap {{
                display: flex;
                align-items: center;
                gap: 13px;
            }}
            .brand-mark {{
                width: 42px;
                height: 42px;
                border-radius: 14px;
                background: linear-gradient(135deg, #E2B869 0%, #B88A38 100%);
                display: flex;
                align-items: center;
                justify-content: center;
                box-shadow: 0 6px 18px rgba(214, 168, 84, 0.24), inset 0 1px 0 rgba(255, 255, 255, 0.35);
                flex-shrink: 0;
            }}
            .app-title {{
                font-size: 1.38rem;
                font-weight: 700;
                letter-spacing: -0.025em;
                color: {THEME_PALETTE["text_primary"]};
                margin: 0;
                line-height: 1.2;
            }}
            .app-sub {{
                font-size: 0.81rem;
                color: {THEME_PALETTE["text_muted"]};
                margin-top: 3px;
            }}
            .header-meta {{
                display: flex;
                align-items: center;
                gap: 8px;
                flex-wrap: wrap;
            }}
            .meta-chip {{
                display: inline-flex;
                align-items: center;
                gap: 8px;
                background: rgba(26, 27, 31, 0.78);
                backdrop-filter: blur(10px);
                border: 1px solid rgba(255, 255, 255, 0.08);
                border-radius: 999px;
                padding: 7px 14px;
                font-size: 0.76rem;
                font-weight: 500;
                color: {THEME_PALETTE["text_secondary"]};
                box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04);
            }}
            .live-dot {{
                width: 7px;
                height: 7px;
                border-radius: 50%;
                background-color: {THEME_PALETTE["accent_emerald"]};
                box-shadow: 0 0 8px rgba(78, 168, 133, 0.7);
                display: inline-block;
            }}

            /* Kartu container penopang filter bar, grafik, & tabel (seragam 22px dengan KPI card) */
            [class*="st-key-card_"] {{
                background: linear-gradient(165deg, rgba(31, 33, 39, 0.86) 0%, rgba(23, 24, 29, 0.90) 100%) !important;
                backdrop-filter: blur(14px) !important;
                -webkit-backdrop-filter: blur(14px) !important;
                border: 1px solid rgba(255, 255, 255, 0.08) !important;
                border-radius: 22px !important;
                padding: 18px 22px !important;
                box-sizing: border-box !important;
                box-shadow: 0 10px 30px rgba(0, 0, 0, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.055) !important;
                transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
            }}
            [class*="st-key-card_"]:hover {{
                border-color: rgba(255, 255, 255, 0.13) !important;
            }}

            /* Label & Dropdown Filter di atas KPI */
            [data-testid="stWidgetLabel"] p,
            [data-testid="stWidgetLabel"] label {{
                color: {THEME_PALETTE["text_muted"]} !important;
                font-size: 0.69rem !important;
                font-weight: 600 !important;
                text-transform: uppercase !important;
                letter-spacing: 0.06em !important;
                margin-bottom: 5px !important;
            }}

            [data-baseweb="select"] > div {{
                background-color: rgba(34, 36, 42, 0.82) !important;
                border: 1px solid rgba(255, 255, 255, 0.09) !important;
                border-radius: 13px !important;
                color: {THEME_PALETTE["text_primary"]} !important;
                min-height: 40px !important;
                padding-left: 4px !important;
                box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.18) !important;
                transition: border-color 0.18s ease, background-color 0.18s ease !important;
            }}
            [data-baseweb="select"] > div:hover,
            [data-baseweb="select"] > div:focus-within {{
                border-color: rgba(214, 168, 84, 0.55) !important;
                background-color: rgba(38, 41, 48, 0.92) !important;
                box-shadow: none !important;
            }}
            [data-baseweb="select"] input,
            [data-baseweb="select"] span {{
                color: {THEME_PALETTE["text_primary"]} !important;
                font-size: 0.82rem !important;
            }}
            [data-baseweb="select"] input::placeholder {{
                color: {THEME_PALETTE["text_muted"]} !important;
            }}
            [data-baseweb="select"] svg {{
                fill: {THEME_PALETTE["text_muted"]} !important;
            }}

            /* Chip pilihan di dalam dropdown berbentuk pill halus */
            [data-baseweb="tag"] {{
                background-color: rgba(214, 168, 84, 0.15) !important;
                color: #E8C47A !important;
                border: 1px solid rgba(214, 168, 84, 0.34) !important;
                border-radius: 999px !important;
                padding: 1px 8px !important;
                font-size: 0.75rem !important;
            }}
            [data-baseweb="tag"] span {{
                color: #E8C47A !important;
                font-weight: 500 !important;
            }}
            [data-baseweb="tag"] svg {{
                fill: #E8C47A !important;
            }}

            /* Menu dropdown popover */
            [data-baseweb="popover"],
            [data-baseweb="popover"] > div,
            ul[role="listbox"] {{
                background-color: #202229 !important;
                border: 1px solid rgba(255, 255, 255, 0.10) !important;
                border-radius: 16px !important;
                padding: 4px !important;
                box-shadow: 0 14px 36px rgba(0, 0, 0, 0.45) !important;
            }}
            li[role="option"] {{
                background-color: transparent !important;
                color: {THEME_PALETTE["text_primary"]} !important;
                font-size: 0.82rem !important;
                border-radius: 10px !important;
                margin: 2px 0 !important;
            }}
            li[role="option"]:hover,
            li[role="option"][aria-selected="true"] {{
                background-color: rgba(214, 168, 84, 0.16) !important;
                color: #F3F4F6 !important;
            }}

            /* Tombol Reset */
            .stButton > button {{
                background-color: rgba(34, 36, 42, 0.85) !important;
                color: {THEME_PALETTE["text_secondary"]} !important;
                border: 1px solid rgba(255, 255, 255, 0.10) !important;
                border-radius: 13px !important;
                height: 40px !important;
                font-size: 0.81rem !important;
                font-weight: 600 !important;
                box-shadow: none !important;
                transition: all 0.18s ease !important;
            }}
            .stButton > button:hover {{
                border-color: rgba(214, 168, 84, 0.65) !important;
                color: {THEME_PALETTE["accent_gold"]} !important;
                background-color: rgba(214, 168, 84, 0.10) !important;
                transform: translateY(-1px);
            }}
            .stButton > button:focus,
            .stButton > button:focus-visible {{
                box-shadow: none !important;
                outline: none !important;
            }}

            /* KPI Cards */
            .kpi-card {{
                background: linear-gradient(165deg, rgba(31, 33, 39, 0.86) 0%, rgba(23, 24, 29, 0.90) 100%);
                backdrop-filter: blur(14px);
                -webkit-backdrop-filter: blur(14px);
                border: 1px solid rgba(255, 255, 255, 0.08);
                border-radius: 22px;
                padding: 20px 22px;
                box-shadow: 0 10px 28px rgba(0, 0, 0, 0.26), inset 0 1px 0 rgba(255, 255, 255, 0.06);
                transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
            }}
            .kpi-card:hover {{
                transform: translateY(-2px);
                border-color: rgba(214, 168, 84, 0.28);
                box-shadow: 0 14px 32px rgba(0, 0, 0, 0.34), inset 0 1px 0 rgba(255, 255, 255, 0.08);
            }}
            .kpi-top {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 12px;
            }}
            .kpi-label {{
                font-size: 0.74rem;
                font-weight: 600;
                color: {THEME_PALETTE["text_muted"]};
                text-transform: uppercase;
                letter-spacing: 0.055em;
            }}
            .kpi-icon {{
                width: 36px;
                height: 36px;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.12);
            }}
            .kpi-value {{
                font-size: 1.75rem;
                font-weight: 700;
                color: {THEME_PALETTE["text_primary"]};
                letter-spacing: -0.025em;
                font-variant-numeric: tabular-nums;
                line-height: 1.15;
            }}
            .kpi-footer {{
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 8px;
                margin-top: 11px;
                font-size: 0.76rem;
                color: {THEME_PALETTE["text_muted"]};
            }}
            .badge-gold {{
                background-color: rgba(214, 168, 84, 0.15);
                color: #E8C47A;
                padding: 3px 10px;
                border-radius: 999px;
                font-weight: 600;
                font-size: 0.72rem;
            }}
            .badge-pos {{
                background-color: rgba(78, 168, 133, 0.16);
                color: #6CC7A3;
                padding: 3px 10px;
                border-radius: 999px;
                font-weight: 600;
                font-size: 0.72rem;
            }}
            .badge-blue {{
                background-color: rgba(94, 143, 196, 0.16);
                color: #87B3E2;
                padding: 3px 10px;
                border-radius: 999px;
                font-weight: 600;
                font-size: 0.72rem;
            }}
            .badge-neg {{
                background-color: rgba(201, 112, 103, 0.18);
                color: #E09189;
                padding: 3px 10px;
                border-radius: 999px;
                font-weight: 600;
                font-size: 0.72rem;
            }}
            .kpi-bar-track {{
                width: 100%;
                height: 4.5px;
                background-color: rgba(255, 255, 255, 0.06);
                border-radius: 999px;
                margin-top: 13px;
                overflow: hidden;
            }}
            .kpi-bar-fill {{
                height: 100%;
                border-radius: 999px;
            }}

            /* Header & Footer di dalam Kartu Grafik */
            .card-head {{
                display: flex;
                justify-content: space-between;
                align-items: flex-start;
                gap: 12px;
                flex-wrap: wrap;
                margin-bottom: 8px;
            }}
            .card-title {{
                font-size: 0.97rem;
                font-weight: 600;
                color: {THEME_PALETTE["text_primary"]};
                letter-spacing: -0.01em;
                margin: 0;
            }}
            .card-sub {{
                font-size: 0.77rem;
                color: {THEME_PALETTE["text_muted"]};
                margin-top: 2px;
            }}
            .card-pill {{
                font-size: 0.72rem;
                font-weight: 600;
                color: #E8C47A;
                background-color: rgba(214, 168, 84, 0.13);
                border: 1px solid rgba(214, 168, 84, 0.28);
                padding: 4px 12px;
                border-radius: 999px;
                white-space: nowrap;
            }}
            .card-note {{
                font-size: 0.79rem;
                line-height: 1.55;
                color: {THEME_PALETTE["text_muted"]};
                border-top: 1px solid rgba(255, 255, 255, 0.06);
                padding-top: 11px;
                margin-top: 4px;
            }}
            .card-note strong {{
                color: {THEME_PALETTE["text_secondary"]};
                font-weight: 600;
            }}

            /* Tabs: TANPA overlay / kotak / focus-ring — murni warna teks + garis bawah */
            [data-testid="stTabs"] [data-baseweb="tab-list"],
            .stTabs [data-baseweb="tab-list"] {{
                gap: 24px !important;
                background: transparent !important;
                background-color: transparent !important;
                backdrop-filter: none !important;
                border: none !important;
                border-bottom: 1px solid rgba(255, 255, 255, 0.08) !important;
                border-radius: 0 !important;
                padding: 0 !important;
                margin-bottom: 18px !important;
                box-shadow: none !important;
            }}

            [data-testid="stTabs"] button[data-baseweb="tab"],
            [data-testid="stTabs"] button[role="tab"],
            .stTabs button[data-baseweb="tab"],
            .stTabs button[role="tab"],
            button[data-baseweb="tab"]:hover,
            button[data-baseweb="tab"]:focus,
            button[data-baseweb="tab"]:focus-visible,
            button[data-baseweb="tab"]:focus:not(:active),
            button[data-baseweb="tab"]:active,
            button[role="tab"]:hover,
            button[role="tab"]:focus,
            button[role="tab"]:focus-visible,
            button[role="tab"]:focus:not(:active),
            button[role="tab"]:active {{
                background: none !important;
                background-color: transparent !important;
                background-image: none !important;
                box-shadow: none !important;
                outline: none !important;
                -webkit-tap-highlight-color: transparent !important;
                border: none !important;
                border-bottom: 2px solid transparent !important;
                border-radius: 0 !important;
                padding: 8px 2px 11px 2px !important;
                margin-bottom: -1px !important;
                color: {THEME_PALETTE["text_muted"]} !important;
                font-size: 0.85rem !important;
                font-weight: 600 !important;
                transition: color 0.18s ease, border-color 0.18s ease !important;
            }}

            button[data-baseweb="tab"] *,
            button[role="tab"] * {{
                background: transparent !important;
                background-color: transparent !important;
                box-shadow: none !important;
                outline: none !important;
                color: inherit !important;
            }}

            button[data-baseweb="tab"]:hover,
            button[role="tab"]:hover {{
                color: {THEME_PALETTE["text_primary"]} !important;
            }}

            [data-testid="stTabs"] button[data-baseweb="tab"][aria-selected="true"],
            [data-testid="stTabs"] button[role="tab"][aria-selected="true"],
            button[data-baseweb="tab"][aria-selected="true"],
            button[data-baseweb="tab"][aria-selected="true"]:hover,
            button[data-baseweb="tab"][aria-selected="true"]:focus,
            button[data-baseweb="tab"][aria-selected="true"]:focus-visible,
            button[data-baseweb="tab"][aria-selected="true"]:focus:not(:active),
            button[data-baseweb="tab"][aria-selected="true"]:active {{
                background: none !important;
                background-color: transparent !important;
                box-shadow: none !important;
                outline: none !important;
                border: none !important;
                border-bottom: 2px solid {THEME_PALETTE["accent_gold"]} !important;
                color: {THEME_PALETTE["accent_gold"]} !important;
            }}

            button[data-baseweb="tab"]::before,
            button[data-baseweb="tab"]::after,
            button[role="tab"]::before,
            button[role="tab"]::after,
            [data-baseweb="tab-highlight"],
            [data-baseweb="tab-border"] {{
                display: none !important;
                background: transparent !important;
                box-shadow: none !important;
                height: 0 !important;
                opacity: 0 !important;
            }}

            [data-baseweb="tab-panel"] {{
                background: transparent !important;
                outline: none !important;
                box-shadow: none !important;
            }}

            /* Dataframe sudut membulat */
            [data-testid="stDataFrame"] > div {{
                border-radius: 14px !important;
                overflow: hidden !important;
                border: 1px solid rgba(255, 255, 255, 0.06) !important;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_kpi_card(
    label: str,
    value: str,
    badge_text: str,
    sub_text: str,
    icon_key: str,
    accent_color: str = "#D6A854",
    badge_type: str = "gold",
    progress_pct: float | None = None,
) -> None:
    badge_cls = {
        "gold": "badge-gold",
        "pos": "badge-pos",
        "blue": "badge-blue",
        "neg": "badge-neg",
    }.get(badge_type, "badge-gold")

    bar_html = ""
    if progress_pct is not None:
        clamped = max(5.0, min(100.0, progress_pct))
        bar_html = (
            f'<div class="kpi-bar-track">'
            f'<div class="kpi-bar-fill" style="width:{clamped:.1f}%; background:linear-gradient(90deg, {accent_color}, {accent_color}BB);"></div>'
            f'</div>'
        )

    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-top">
                <div class="kpi-label">{label}</div>
                <div class="kpi-icon" style="color:{accent_color}; background-color:{accent_color}1F; border:1px solid {accent_color}33;">
                    {SVG_ICONS[icon_key]}
                </div>
            </div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-footer">
                <span class="{badge_cls}">{badge_text}</span>
                <span>{sub_text}</span>
            </div>
            {bar_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_card_header(title: str, subtitle: str, pill: str = "") -> None:
    pill_html = f'<div class="card-pill">{pill}</div>' if pill else ""
    st.markdown(
        f"""
        <div class="card-head">
            <div>
                <div class="card-title">{title}</div>
                <div class="card-sub">{subtitle}</div>
            </div>
            {pill_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_card_note(text: str) -> None:
    st.markdown(f'<div class="card-note"><strong>Catatan:</strong> {text}</div>', unsafe_allow_html=True)


def style_plotly_fig(
    fig,
    xaxis_title: str = "",
    yaxis_title: str = "",
    height: int = 330,
    is_geo: bool = False,
    show_legend: bool = True,
):
    fig.update_layout(
        title=None,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=THEME_PALETTE["text_secondary"], family="Inter, sans-serif", size=11.5),
        showlegend=show_legend,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0,
            bgcolor="rgba(0,0,0,0)",
            title_text="",
            font=dict(size=11, color=THEME_PALETTE["text_secondary"]),
        ),
        hoverlabel=dict(
            bgcolor="#18191E",
            bordercolor="#343741",
            font=dict(color="#F3F4F6", size=12, family="Inter, sans-serif"),
        ),
        margin=dict(l=6, r=10, t=34 if show_legend else 12, b=8),
        height=height,
    )

    if is_geo:
        fig.update_layout(margin=dict(l=0, r=0, t=4, b=0))
        fig.update_geos(
            bgcolor="rgba(0,0,0,0)",
            landcolor="#23252C",
            lakecolor="#1A1B1F",
            subunitcolor="#1A1B1F",
            countrycolor="#343741",
            showlakes=True,
            showframe=False,
        )
    else:
        fig.update_xaxes(
            title_text=xaxis_title,
            title_font=dict(size=11, color=THEME_PALETTE["text_muted"]),
            tickfont=dict(size=11, color=THEME_PALETTE["text_muted"]),
            gridcolor="rgba(255, 255, 255, 0.05)",
            showline=True,
            linecolor="rgba(255, 255, 255, 0.08)",
            zeroline=False,
        )
        fig.update_yaxes(
            title_text=yaxis_title,
            title_font=dict(size=11, color=THEME_PALETTE["text_muted"]),
            tickfont=dict(size=11, color=THEME_PALETTE["text_muted"]),
            gridcolor="rgba(255, 255, 255, 0.05)",
            showline=False,
            zerolinecolor="#343741",
        )

    return fig