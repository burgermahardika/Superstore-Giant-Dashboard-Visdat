import os
import pandas as pd
import streamlit as st
from sqlalchemy import create_engine, text

def _get_db_url() -> str:
    if "SUPABASE_DB_URL" in st.secrets:
        return st.secrets["SUPABASE_DB_URL"]
    return os.environ.get("SUPABASE_DB_URL", "")

@st.cache_resource
def get_engine():
    db_url = _get_db_url()
    if not db_url:
        return None
    return create_engine(db_url, pool_pre_ping=True)

@st.cache_data(ttl=300, show_spinner="Memuat data pengiriman dari Supabase...")
def load_shipments_data() -> pd.DataFrame:
    engine = get_engine()
    if engine is None:
        raise RuntimeError(
            "SUPABASE_DB_URL belum diatur di Streamlit Secrets (.streamlit/secrets.toml) atau environment variable."
        )
    query = text("""
        SELECT
            row_id, order_id, order_date, ship_date, order_year,
            lead_time_days, ship_mode, segment, country, region,
            state, city, postal_code, category, sub_category,
            product_name, sales, quantity, discount, profit, profit_margin_pct
        FROM public.logistics_shipments
    """)
    with engine.connect() as conn:
        df = pd.read_sql(query, conn)

    df["order_year"] = df["order_year"].astype(int)
    df["lead_time_days"] = df["lead_time_days"].astype(int)
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["ship_date"] = pd.to_datetime(df["ship_date"])
    return df