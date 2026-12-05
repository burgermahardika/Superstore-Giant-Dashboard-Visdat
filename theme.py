import streamlit as st

THEME_PALETTE = {
    "bg_main": "#0B1120",
    "bg_card": "#111827",
    "border": "#1F2937",
    "text_primary": "#F8FAFC",
    "text_muted": "#94A3B8",
    "accent_amber": "#F59E0B",
    "accent_cyan": "#38BDF8",
    "accent_emerald": "#10B981",
    "accent_rose": "#F43F5E",
    "discrete_colors": ["#F59E0B", "#38BDF8", "#10B981", "#A78BFA", "#F43F5E"],
    "sequential_scale": ["#1E293B", "#0284C7", "#F59E0B", "#DC2626"],
}


def apply_custom_theme() -> None:
    st.markdown(
        f"""
        <style>
            .stApp {{
                background-color: {THEME_PALETTE["bg_main"]};
                color: {THEME_PALETTE["text_primary"]};
            }}
            [data-testid="stSidebar"] {{
                background-color: {THEME_PALETTE["bg_card"]};
                border-right: 1px solid {THEME_PALETTE["border"]};
            }}
            .kpi-card {{
                background-color: {THEME_PALETTE["bg_card"]};
                border: 1px solid {THEME_PALETTE["border"]};
                border-left: 4px solid {THEME_PALETTE["accent_amber"]};
                border-radius: 10px;
                padding: 14px 16px;
                margin-bottom: 10px;
            }}
            .kpi-label {{
                font-size: 0.8rem;
                color: {THEME_PALETTE["text_muted"]};
                text-transform: uppercase;
                letter-spacing: 0.04em;
            }}
            .kpi-value {{
                font-size: 1.55rem;
                font-weight: 700;
                color: {THEME_PALETTE["text_primary"]};
                margin-top: 2px;
            }}
            .insight-box {{
                background-color: {THEME_PALETTE["bg_card"]};
                border: 1px solid {THEME_PALETTE["border"]};
                border-radius: 8px;
                padding: 10px 14px;
                font-size: 0.9rem;
                color: {THEME_PALETTE["text_muted"]};
                margin-top: -6px;
                margin-bottom: 18px;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def style_plotly_fig(
    fig,
    title: str,
    xaxis_title: str = "",
    yaxis_title: str = "",
    height: int = 390,
    is_geo: bool = False,
):
    fig.update_layout(
        title=dict(text=title, font=dict(size=15, color=THEME_PALETTE["text_primary"])),
        paper_bgcolor=THEME_PALETTE["bg_card"],
        plot_bgcolor=THEME_PALETTE["bg_card"],
        font=dict(color=THEME_PALETTE["text_primary"]),
        legend=dict(bgcolor="rgba(17,24,39,0.75)", bordercolor="#1F2937"),
        margin=dict(l=40, r=24, t=50, b=40),
        height=height,
    )
    if is_geo:
        fig.update_geos(
            bgcolor=THEME_PALETTE["bg_card"],
            landcolor="#1E293B",
            lakecolor=THEME_PALETTE["bg_main"],
            subunitcolor="#334155",
            countrycolor="#334155",
            showlakes=True,
        )
    else:
        fig.update_xaxes(title_text=xaxis_title, gridcolor="#1E293B", zerolinecolor="#334155")
        fig.update_yaxes(title_text=yaxis_title, gridcolor="#1E293B", zerolinecolor="#334155")
    return fig