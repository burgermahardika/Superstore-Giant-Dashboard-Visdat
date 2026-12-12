<h1 align="center">Dashboard Intelijen Logistik &amp; Lead Time Pengiriman</h1>

<p align="center">
  Aplikasi web visualisasi data interaktif berbasis <b>Python, Streamlit, Plotly, dan Supabase (PostgreSQL)</b> untuk menganalisis <i>lead time</i> pengiriman serta nilai distribusi pada sektor <b>Logistik</b>.
</p>

<hr>

<h2>📊 Pertanyaan Analitis Bisnis</h2>

<ol>
  <li>Bagaimana tren rata-rata <i>lead time</i> pengiriman dan volume kiriman antar tahun (<code>order_year</code>) berdasarkan moda layanan (<code>ship_mode</code>)?</li>
  <li>Wilayah (<code>region</code>, <code>state</code>, dan <code>city</code>) mana yang mencatat rata-rata <i>lead time</i> tertinggi sebagai prioritas evaluasi rute dan penjadwalan?</li>
  <li>Bagaimana perbandingan rata-rata <i>lead time</i> antar kategori produk (<code>category</code>) dan moda pengiriman (<code>ship_mode</code>)?</li>
  <li>Bagaimana sebaran <i>lead time</i> (median, IQR, <i>outlier</i>) serta hubungan nilai kiriman (<code>sales</code>) terhadap profitabilitas (<code>profit</code>)?</li>
</ol>

<h2>🚀 Fitur Dashboard</h2>

<ul>
  <li><b>5 Filter Interaktif:</b> Tahun (<code>order_year</code> berupa angka tahun saja), <code>Region</code>, <code>State</code>, <code>City</code>, dan <code>Category</code>.</li>
  <li><b>6 Jenis Visualisasi Plotly:</b> <i>Time-Series Line Chart</i>, <i>Choropleth Map</i> AS, <i>Grouped Bar Chart</i>, <i>Treemap</i>, <i>Box Plot</i>, dan <i>Scatter Plot</i>, lengkap dengan judul berbasis temuan dan interpretasi singkat.</li>
  <li><b>Tema Kustom Sektor Logistik:</b> Palet gelap <i>slate</i> (<code>#0B1120</code> / <code>#111827</code>) dengan aksen <i>amber</i> (<code>#F59E0B</code>) dan <i>cyan</i> (<code>#38BDF8</code>), termasuk penyesuaian latar belakang peta geospasial.</li>
</ul>