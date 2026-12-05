from pathlib import Path
import pandas as pd


def load_and_clean_shipments(csv_path: str | Path) -> pd.DataFrame:
    """Membaca dataset CSV mentah dan mengembalikan DataFrame siap pakai untuk tabel logistics_shipments."""
    path = Path(csv_path)

    for enc in ("utf-8", "latin1", "cp1252"):
        try:
            raw_df = pd.read_csv(path, encoding=enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        raise ValueError(f"Gagal membaca file '{path}' dengan encoding yang didukung.")

    df = raw_df.drop_duplicates().copy()
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], errors="coerce")
    df = df.dropna(subset=["Order Date", "Ship Date"])

    clean_df = pd.DataFrame({
        "row_id": df["Row ID"].astype(int),
        "order_id": df["Order ID"].astype(str).str.strip(),
        "order_date": df["Order Date"].dt.date,
        "ship_date": df["Ship Date"].dt.date,
        "order_year": df["Order Date"].dt.year.astype(int),
        "lead_time_days": (df["Ship Date"] - df["Order Date"]).dt.days.astype(int),
        "ship_mode": df["Ship Mode"].astype(str).str.strip(),
        "segment": df["Segment"].astype(str).str.strip(),
        "country": df["Country"].astype(str).str.strip(),
        "region": df["Region"].astype(str).str.strip(),
        "state": df["State"].astype(str).str.strip(),
        "city": df["City"].astype(str).str.strip(),
        "postal_code": df["Postal Code"].astype(str).str.strip(),
        "category": df["Category"].astype(str).str.strip(),
        "sub_category": df["Sub-Category"].astype(str).str.strip(),
        "product_name": df["Product Name"].astype(str).str.strip(),
        "sales": df["Sales"].astype(float),
        "quantity": df["Quantity"].astype(int),
        "discount": df["Discount"].astype(float),
        "profit": df["Profit"].astype(float),
    })

    clean_df["profit_margin_pct"] = (
        (clean_df["profit"] / clean_df["sales"].replace(0, pd.NA)) * 100
    ).fillna(0.0).round(2)

    return clean_df