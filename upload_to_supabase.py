import os
from sqlalchemy import create_engine, text

from data_prep import load_and_clean_shipments

CSV_PATH = "Sample - Superstore.csv"
DATABASE_URL = os.environ.get("SUPABASE_DB_URL", "")

if not DATABASE_URL:
    raise ValueError("Set environment variable SUPABASE_DB_URL terlebih dahulu.")

clean_df = load_and_clean_shipments(CSV_PATH)

engine = create_engine(DATABASE_URL)
with engine.begin() as conn:
    conn.execute(text("TRUNCATE TABLE public.logistics_shipments;"))
    clean_df.to_sql(
        "logistics_shipments",
        con=conn,
        schema="public",
        if_exists="append",
        index=False,
        chunksize=500,
        method="multi",
    )

print(f"Berhasil mengunggah {len(clean_df):,} baris ke Supabase.")