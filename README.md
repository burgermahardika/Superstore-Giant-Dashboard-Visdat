# Dashboard Intelijen Logistik & Lead Time Pengiriman

Aplikasi web visualisasi data interaktif berbasis Python, Streamlit, Plotly, dan Supabase (PostgreSQL) untuk menganalisis *lead time* pengiriman serta nilai distribusi pada sektor **Logistik**.

## Pertanyaan Analitis Bisnis
1. Bagaimana tren rata-rata *lead time* pengiriman dan volume kiriman antar tahun (`order_year`) berdasarkan moda layanan (`ship_mode`)?
2. Wilayah (`region`, `state`, dan `city`) mana yang mencatat rata-rata *lead time* tertinggi sebagai prioritas evaluasi rute dan penjadwalan?
3. Bagaimana perbandingan rata-rata *lead time* antar kategori produk (`category`) dan moda pengiriman (`ship_mode`)?
4. Bagaimana sebaran *lead time* (median, IQR, *outlier*) serta hubungan nilai kiriman (`sales`) terhadap profitabilitas (`profit`)?

## Fitur Dashboard
- **5 Filter Interaktif:** Tahun (`order_year` berupa angka tahun saja), `Region`, `State`, `City`, dan `Category`.
- **6 Jenis Visualisasi Plotly:** *Time-Series Line Chart*, *Choropleth Map* AS, *Grouped Bar Chart*, *Treemap*, *Box Plot*, dan *Scatter Plot*, lengkap dengan judul berbasis temuan dan interpretasi singkat.
- **Tema Kustom Sektor Logistik:** Palet gelap *slate* (`#0B1120` / `#111827`) dengan aksen *amber* (`#F59E0B`) dan *cyan* (`#38BDF8`), termasuk penyesuaian latar belakang peta geospasial.
