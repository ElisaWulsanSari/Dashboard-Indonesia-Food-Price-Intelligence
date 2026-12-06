"""
Indonesia Food Price Intelligence
Dashboard BI & Data Storytelling - Harga Komoditas Pangan Strategis Indonesia (2022-2026)
Dataset : Indonesia PIHPS Food Commodity Prices Dataset (2022-2026)
Mata Kuliah : Visualisasi Data  |  Stack : Python, Streamlit, Plotly
"""
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

warnings.filterwarnings("ignore")

st.set_page_config(
    page_title="Indonesia Food Price Intelligence",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =============================================================================
# KONSTANTA
# =============================================================================
DATA_DIR = Path(__file__).parent / "data_komoditas_pangan"
KOMODITAS = {
    "beras": "Beras", "bawang_merah": "Bawang Merah", "bawang_putih": "Bawang Putih",
    "cabai_merah": "Cabai Merah", "cabai_rawit": "Cabai Rawit", "daging_ayam": "Daging Ayam",
    "daging_sapi": "Daging Sapi", "gula_pasir": "Gula Pasir", "minyak_goreng": "Minyak Goreng",
    "telur_ayam": "Telur Ayam",
}
PASAR = {"tradisional": "Pasar Tradisional", "modern": "Pasar Modern", "produsen": "Produsen"}
FOLDER = {"tradisional": "pasar_tradisional", "modern": "pasar_modern", "produsen": "produsen"}
WARNA = {"Pasar Tradisional": "#1d4e89", "Pasar Modern": "#e4572e", "Produsen": "#2a9d8f"}
NAVY, CORAL, TEAL, GREY = "#0b1f3a", "#e4572e", "#2a9d8f", "#6b7280"
BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
BULAN_PENUH = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
HALAMAN = ["Overview", "Tren Harga", "Analisis Regional", "Rantai Pasokan",
           "Volatilitas & Risiko", "Proyeksi Harga", "Business Insights", "Data Management"]
DESKRIPSI = {
    "Overview": "Ringkasan eksekutif, KPI, dan papan komoditas",
    "Tren Harga": "Tren, rata-rata bergerak, pola musiman, dan peristiwa penting",
    "Analisis Regional": "Disparitas harga antarprovinsi dan perbandingan wilayah",
    "Rantai Pasokan": "Markup harga dari produsen hingga pasar modern",
    "Volatilitas & Risiko": "Peta risiko dan keterkaitan antarkomoditas",
    "Proyeksi Harga": "Proyeksi jangka pendek dengan uji akurasi (backtest)",
    "Business Insights": "Narasi data storytelling dan rekomendasi",
    "Data Management": "Kualitas data, anomali, dan unduhan",
}
# Peristiwa acuan (tanggal berdasarkan penetapan pemerintah/kalender nasional; kutip sumber resmi di laporan)
PERISTIWA = [
    ("2022-04-03", "Awal Ramadan", "Ramadan & Idul Fitri"), ("2022-05-02", "Idul Fitri", "Ramadan & Idul Fitri"),
    ("2023-03-23", "Awal Ramadan", "Ramadan & Idul Fitri"), ("2023-04-22", "Idul Fitri", "Ramadan & Idul Fitri"),
    ("2024-03-11", "Awal Ramadan", "Ramadan & Idul Fitri"), ("2024-04-10", "Idul Fitri", "Ramadan & Idul Fitri"),
    ("2025-03-01", "Awal Ramadan", "Ramadan & Idul Fitri"), ("2025-03-31", "Idul Fitri", "Ramadan & Idul Fitri"),
    ("2022-12-25", "Natal", "Natal & Tahun Baru"), ("2023-12-25", "Natal", "Natal & Tahun Baru"),
    ("2024-12-25", "Natal", "Natal & Tahun Baru"), ("2025-12-25", "Natal", "Natal & Tahun Baru"),
    ("2022-04-28", "Larangan ekspor CPO", "Kebijakan"), ("2022-09-03", "Kenaikan harga BBM", "Kebijakan"),
]

LOGO = """<svg width="40" height="40" viewBox="0 0 40 40" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1d4e89"/><stop offset="1" stop-color="#e4572e"/></linearGradient></defs>
<rect width="40" height="40" rx="11" fill="url(#lg)"/>
<polyline points="8,27 15,20 21,24 32,11" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="32" cy="11" r="2.7" fill="#fff"/><path d="M9 33h22" stroke="#fff" stroke-opacity=".55" stroke-width="2" stroke-linecap="round"/></svg>"""

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
:root{--navy:#0b1f3a;--blue:#1d4e89;--coral:#e4572e;--teal:#2a9d8f;--grey:#6b7280;--line:#e5e7eb;}
html, body, [class*="css"], .stMarkdown, button, input {font-family:'Inter','Segoe UI',sans-serif;}
.block-container{padding-top:1.2rem;padding-bottom:2rem;max-width:1560px;}
header[data-testid="stHeader"]{background:transparent;}
.stAppDeployButton{display:none;}
[data-testid="stSidebar"]{background:#f8fafc;border-right:1px solid var(--line);}
[data-testid="stSidebar"] [role="radiogroup"]{gap:2px;}
[data-testid="stSidebar"] [role="radiogroup"] label{padding:8px 12px;border-radius:10px;width:100%;transition:.15s;}
[data-testid="stSidebar"] [role="radiogroup"] label:hover{background:#eaf0f8;}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked){background:var(--navy);}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) *{color:#fff !important;font-weight:600;}
[data-testid="stSidebar"] [role="radiogroup"] label > div:first-child{display:none;}
[data-testid="stSidebarHeader"]{height:2.2rem;min-height:0;padding:.5rem 1rem 0 1rem;margin-bottom:0;}
[data-testid="stSidebarUserContent"]{padding-top:0 !important;margin-top:-.4rem;}
[data-testid="stSidebar"] [role="radiogroup"] label{padding:6px 12px !important;}
.banner-brand{display:flex;align-items:center;gap:12px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.22);
  border-radius:16px;padding:10px 18px 10px 12px;}
.banner-brand b{display:block;font-size:1rem;color:#fff;line-height:1.2;}
.banner-brand span{font-size:.76rem;color:#cfdcee;}
.brand{display:flex;align-items:center;gap:12px;margin:0 0 10px 0;}
.brand b{display:block;font-size:1.02rem;color:var(--navy);line-height:1.15;}
.brand span{font-size:.68rem;letter-spacing:.14em;color:var(--grey);}
.banner{background:linear-gradient(120deg,#0b1f3a 0%,#123a6b 62%,#7c2d3a 135%);color:#fff;border-radius:20px;
  padding:24px 30px;display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap;
  box-shadow:0 10px 30px rgba(11,31,58,.18);}
.banner h1{margin:0;font-size:2rem;font-weight:800;color:#fff;letter-spacing:-.02em;}
.banner p{margin:6px 0 0 0;color:#cfdcee;font-size:1rem;}
.chip{display:inline-block;border:1px solid rgba(255,255,255,.3);background:rgba(255,255,255,.09);
  border-radius:999px;padding:6px 14px;margin:3px 3px;font-size:.84rem;color:#fff;}
.kpi{background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px 18px 10px 18px;height:100%;
  box-shadow:0 1px 2px rgba(0,0,0,.04);}
.kpi-l{font-size:.8rem;color:var(--grey);font-weight:500;}
.kpi-v{font-size:1.65rem;font-weight:800;color:var(--navy);margin:2px 0 6px 0;letter-spacing:-.02em;}
.badge{display:inline-block;border-radius:999px;padding:3px 10px;font-size:.74rem;font-weight:600;}
.badge.up{background:#fde8e4;color:#b3341a;} .badge.down{background:#dff5ef;color:#17705f;}
.badge.flat{background:#eef0f3;color:#4b5563;} .badge.warn{background:#fff1d6;color:#8a5a00;}
.kpi svg{display:block;margin-top:6px;}
.story{display:flex;gap:14px;flex-wrap:wrap;margin:14px 0;}
.story > div{flex:1 1 280px;background:#fff;border:1px solid var(--line);border-top:4px solid var(--blue);
  border-radius:14px;padding:14px 18px;color:#1f2937;font-size:.95rem;line-height:1.55;}
.story > div:nth-child(2){border-top-color:var(--coral);} .story > div:nth-child(3){border-top-color:var(--teal);}
.story h4{margin:0 0 6px 0;font-size:.78rem;letter-spacing:.1em;color:var(--grey);text-transform:uppercase;}
.callout{border-left:5px solid var(--coral);background:#fff6f3;padding:13px 18px;border-radius:10px;margin:10px 0 16px 0;color:#1f2937;}
.callout b{color:var(--navy);}
.sec{font-size:1.15rem;font-weight:700;color:var(--navy);margin:6px 0 0 0;}
.sub{color:var(--grey);margin:0 0 4px 0;font-size:.9rem;}
.footer{color:var(--grey);font-size:.78rem;text-align:center;margin-top:28px;border-top:1px solid var(--line);padding-top:12px;}
</style>
""",
    unsafe_allow_html=True,
)


# =============================================================================
# UTILITAS TAMPILAN
# =============================================================================
def rp(x):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "-"
    return "Rp " + f"{x:,.0f}".replace(",", ".")


def num(x, d=1):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def bln_id(t):
    return f"{BULAN_PENUH[t.month - 1]} {t.year}"


def tgl_id(t):
    return f"{t.day} {BULAN_PENUH[t.month - 1]} {t.year}"


def singkat(t, tahun_pendek=False):
    return f"{BULAN[t.month - 1]} {str(t.year)[2:] if tahun_pendek else t.year}"


def sgn(x, d=1):
    return f"{x:+,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def pct(x, d=1):
    return "n/a" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x:+.{d}f}%".replace(".", ",")


def tampil(fig, height=420, hover="x unified"):
    fig.update_layout(
        height=height, margin=dict(l=8, r=8, t=28, b=8), template="plotly_white", hovermode=hover,
        legend=dict(orientation="h", y=1.1, x=0, title=None),
        font=dict(family="Inter, Segoe UI, sans-serif", size=12, color="#1f2937"),
        hoverlabel=dict(bgcolor="white", font_size=12), colorway=[NAVY, CORAL, TEAL, "#f2a541", "#7c3aed", "#0ea5e9"],
    )
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(gridcolor="#eef0f3", zeroline=False)
    with st.container(border=True):
        st.plotly_chart(fig, width="stretch")


def judul(teks, sub=None):
    st.markdown(f'<p class="sec">{teks}</p>', unsafe_allow_html=True)
    if sub:
        st.markdown(f'<p class="sub">{sub}</p>', unsafe_allow_html=True)


def callout(html):
    st.markdown(f'<div class="callout">{html}</div>', unsafe_allow_html=True)


def spark(vals, color=NAVY, w=150, h=36):
    v = pd.Series(vals).dropna().astype(float).values
    if len(v) < 2:
        return ""
    lo, hi = v.min(), v.max()
    rng = (hi - lo) or 1.0
    xs = np.linspace(2, w - 2, len(v))
    ys = h - 3 - (v - lo) / rng * (h - 8)
    pts = " ".join(f"{num(x,1)},{num(y,1)}" for x, y in zip(xs, ys))
    area = f"2,{h} {pts} {w - 2},{h}"
    return (f'<svg width="100%" height="{h}" viewBox="0 0 {w} {h}" preserveAspectRatio="none">'
            f'<polygon points="{area}" fill="{color}" fill-opacity=".10"/>'
            f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/></svg>')


def kpi(label, value, badge, kind, vals, color=NAVY):
    st.markdown(
        f'<div class="kpi"><div class="kpi-l">{label}</div><div class="kpi-v">{value}</div>'
        f'<span class="badge {kind}">{badge}</span>{spark(vals, color)}</div>', unsafe_allow_html=True)


def arah_badge(delta):
    """Untuk harga: naik = merah (memberatkan konsumen), turun = hijau."""
    if delta is None or np.isnan(delta):
        return "n/a", "flat"
    if abs(delta) < 0.5:
        return f"● {pct(delta)}", "flat"
    return (f"▲ {pct(delta)}", "up") if delta > 0 else (f"▼ {pct(delta)}", "down")


def peristiwa(fig, pilih, a, b, slug):
    for tgl, label, kat in PERISTIWA:
        if kat not in pilih or not (a <= pd.Timestamp(tgl) <= b):
            continue
        if label == "Larangan ekspor CPO" and slug != "minyak_goreng":
            continue
        fig.add_shape(type="line", x0=tgl, x1=tgl, yref="paper", y0=0, y1=1, line=dict(color="#9ca3af", width=1, dash="dot"))
        fig.add_annotation(x=tgl, y=1, yref="paper", text=label, showarrow=False, textangle=-90,
                           xanchor="left", yanchor="top", font=dict(size=9, color=GREY))


# =============================================================================
# DATA
# =============================================================================
@st.cache_data(show_spinner="Memuat dataset...")
def muat_mentah(slug: str) -> pd.DataFrame:
    bagian = []
    for kode, folder in FOLDER.items():
        f = DATA_DIR / folder / "Cleaned_After_Imputation" / f"final_komoditas_{kode}_{slug}_2022_2026.csv"
        d = pd.read_csv(f)
        d["Date_Param"] = pd.to_datetime(d["Date_Param"])
        p = d.melt(id_vars="Date_Param", var_name="provinsi", value_name="harga")
        p["pasar"] = PASAR[kode]
        bagian.append(p.rename(columns={"Date_Param": "tanggal"}))
    df = pd.concat(bagian, ignore_index=True)
    df["harga"] = df["harga"].astype("float64")
    df["provinsi"] = df["provinsi"].astype("category")
    df["pasar"] = df["pasar"].astype("category")
    return df


@st.cache_data(show_spinner=False)
def muat_bersih(slug: str, rasio: float) -> pd.DataFrame:
    """Nilai di luar [median/rasio, median*rasio] per pasangan provinsi-pasar dianggap anomali -> NaN."""
    df = muat_mentah(slug).copy()
    if rasio > 0:
        med = df.groupby(["pasar", "provinsi"], observed=True)["harga"].transform("median")
        df.loc[(df["harga"] > rasio * med) | (df["harga"] < med / rasio), "harga"] = np.nan
    return df


@st.cache_data(show_spinner="Menghitung seluruh komoditas...")
def papan_komoditas(pasar: str, rasio: float, awal, akhir, provinsi: tuple) -> pd.DataFrame:
    rows = []
    for slug, nama in KOMODITAS.items():
        d = muat_bersih(slug, rasio)
        d = d[(d["pasar"] == pasar) & (d["tanggal"] >= awal) & (d["tanggal"] <= akhir) & (d["provinsi"].isin(provinsi))]
        s = d.groupby("tanggal")["harga"].mean().dropna()
        if len(s) < 60:
            continue
        t_end = s.index.max()
        now = s[s.index > t_end - pd.Timedelta(days=30)].mean()
        prev = s[(s.index <= t_end - pd.Timedelta(days=30)) & (s.index > t_end - pd.Timedelta(days=60))].mean()
        yago = s[(s.index <= t_end - pd.Timedelta(days=365)) & (s.index > t_end - pd.Timedelta(days=395))].mean()
        rows.append({
            "Komoditas": nama, "Harga 30 hari (Rp)": now,
            "Δ 30 hari (%)": (now / prev - 1) * 100 if prev == prev else np.nan,
            "Δ YoY (%)": (now / yago - 1) * 100 if yago == yago else np.nan,
            "CV (%)": s.std() / s.mean() * 100,
            "Tren 26 minggu": s.resample("W").mean().tail(26).tolist(),
        })
    return pd.DataFrame(rows)


def harian_nasional(df):
    return df.groupby(["pasar", "tanggal"], observed=True)["harga"].mean().reset_index()


def agregasi(df, freq):
    h = harian_nasional(df)
    if freq == "D":
        return h
    return h.set_index("tanggal").groupby("pasar", observed=True)["harga"].resample(freq).mean().reset_index()


# =============================================================================
# SIDEBAR
# =============================================================================
KEYS = ["f_slug", "f_pasar", "f_tangani", "f_rasio", "f_rentang"]


def reset_filter():
    for k in list(st.session_state.keys()):
        if k in KEYS or k.startswith("f_prov_"):
            st.session_state.pop(k, None)


with st.sidebar:
    st.markdown(f'<div class="brand">{LOGO}<div><b>Food Price Intelligence</b><span>INDONESIA · 2022–2026</span></div></div>',
                unsafe_allow_html=True)
    halaman = st.radio("Navigasi", HALAMAN, label_visibility="collapsed")
    st.divider()
    st.markdown("**FILTER GLOBAL**")
    slug = st.selectbox("Komoditas", list(KOMODITAS), format_func=KOMODITAS.get, key="f_slug")
    kode_pasar = st.selectbox("Jenis pasar", list(PASAR), format_func=PASAR.get, index=0, key="f_pasar")
    tangani = st.toggle("Tangani anomali ekstrem", value=True, key="f_tangani",
                        help="Harga yang menyimpang jauh dari median provinsi (anomali input) diabaikan dalam agregasi.")
    rasio = st.slider("Ambang rasio terhadap median", 3.0, 10.0, 4.0, 0.5, key="f_rasio") if tangani else 0.0

pasar_nama, komoditas_nama = PASAR[kode_pasar], KOMODITAS[slug]
df_all = muat_bersih(slug, float(rasio))
df_pasar = df_all[df_all["pasar"] == pasar_nama]
tmin, tmax = df_all["tanggal"].min().date(), df_all["tanggal"].max().date()

with st.sidebar:
    rentang = st.date_input("Periode", value=(tmin, tmax), min_value=tmin, max_value=tmax, key="f_rentang")
    opsi_prov = sorted(df_pasar["provinsi"].dropna().unique().tolist())
    provinsi = st.multiselect("Provinsi", opsi_prov, default=opsi_prov, key=f"f_prov_{slug}_{kode_pasar}")
    st.button("Reset filter", width="stretch", on_click=reset_filter)
    st.caption("Dataset: Indonesia PIHPS Food Commodity Prices Dataset (2022–2026), data harian setelah imputasi.")

if not isinstance(rentang, tuple) or len(rentang) != 2:
    st.info("Pilih tanggal awal dan akhir pada filter Periode.")
    st.stop()
if not provinsi:
    st.warning("Pilih minimal satu provinsi.")
    st.stop()

awal, akhir = pd.Timestamp(rentang[0]), pd.Timestamp(rentang[1])
filt = lambda d: d[(d["tanggal"] >= awal) & (d["tanggal"] <= akhir) & (d["provinsi"].isin(provinsi))]
df_f, df_m = filt(df_pasar), filt(df_all)
if df_f["harga"].dropna().empty:
    st.warning("Tidak ada data pada kombinasi filter ini.")
    st.stop()

st.markdown(
    f"""<div class="banner"><div><h1>{halaman}</h1><p>{komoditas_nama} · {pasar_nama} — {DESKRIPSI[halaman]}</p></div>
<div class="banner-brand">{LOGO}<div><b>Indonesia Food Price Intelligence</b><span>Harga komoditas pangan strategis · 2022–2026</span></div></div></div>""",
    unsafe_allow_html=True)
st.write("")

# Besaran turunan lintas halaman
harian = harian_nasional(df_f).set_index("tanggal")["harga"].dropna()
t_end = harian.index.max()
n30 = harian[harian.index > t_end - pd.Timedelta(days=30)].mean()
p30 = harian[(harian.index <= t_end - pd.Timedelta(days=30)) & (harian.index > t_end - pd.Timedelta(days=60))].mean()
a30 = harian[harian.index < harian.index.min() + pd.Timedelta(days=30)].mean()
y30 = harian[(harian.index <= t_end - pd.Timedelta(days=365)) & (harian.index > t_end - pd.Timedelta(days=395))].mean()
cv = harian.std() / harian.mean() * 100
prov_30 = df_f[df_f["tanggal"] > t_end - pd.Timedelta(days=30)].groupby("provinsi", observed=True)["harga"].mean().dropna().sort_values()
kat_cv = "Rendah" if cv < 5 else ("Sedang" if cv < 15 else "Tinggi")


# =============================================================================
# HALAMAN
# =============================================================================
def halaman_overview():
    k = st.columns(5)
    with k[0]:
        b, kd = arah_badge((n30 / p30 - 1) * 100)
        kpi("Harga rata-rata 30 hari terakhir", rp(n30), b + " vs 30 hari lalu", kd, harian.tail(90), NAVY)
    with k[1]:
        b, kd = arah_badge((n30 / a30 - 1) * 100)
        kpi("Perubahan sejak awal periode", pct((n30 / a30 - 1) * 100), b.split(" ")[0] + f" dari {rp(a30)}", kd,
            harian.resample("MS").mean(), CORAL)
    with k[2]:
        yoy = (n30 / y30 - 1) * 100 if y30 == y30 else np.nan
        b, kd = arah_badge(yoy)
        kpi("Perubahan tahunan (YoY)", pct(yoy), b if yoy == yoy else "perlu data ≥ 1 tahun", kd, harian.resample("W").mean().tail(52), TEAL)
    with k[3]:
        kpi("Volatilitas (CV)", f"{num(cv)}%", f"Kategori {kat_cv}", "warn" if kat_cv != "Rendah" else "down",
            harian.rolling(30).std().dropna().tail(180), "#f2a541")
    with k[4]:
        kpi("Disparitas maks/min", f"{num(prov_30.iloc[-1] / prov_30.iloc[0], 2)}×", f"{prov_30.index[-1]} termahal", "flat",
            prov_30.values, GREY)
    st.caption("Kategori volatilitas bersifat indikatif: CV < 5% rendah, 5–15% sedang, ≥ 15% tinggi. Warna merah pada harga berarti kenaikan (memberatkan konsumen).")

    arah = "naik" if n30 > a30 else "turun"
    sit = (f"Harga {komoditas_nama.lower()} di {pasar_nama.lower()} saat ini rata-rata <b>{rp(n30)}</b>, "
           f"{arah} <b>{num(abs((n30 / a30 - 1) * 100),1)}%</b> dibanding awal periode.")
    tem = (f"Harga tertinggi di <b>{prov_30.index[-1]}</b> ({rp(prov_30.iloc[-1])}) dan terendah di <b>{prov_30.index[0]}</b> "
           f"({rp(prov_30.iloc[0])}): selisih <b>{rp(prov_30.iloc[-1] - prov_30.iloc[0])}</b>.")
    imp = ("Volatilitas " + kat_cv.lower() + f" (CV {num(cv)}%). " +
           ("Perlu pemantauan ketat dan cadangan stok pada wilayah mahal." if kat_cv != "Rendah"
            else "Pasokan relatif stabil; fokus pada pemerataan harga antarwilayah."))
    st.markdown(f'<div class="story"><div><h4>Situasi</h4>{sit}</div><div><h4>Temuan</h4>{tem}</div><div><h4>Implikasi</h4>{imp}</div></div>',
                unsafe_allow_html=True)

    c1, c2 = st.columns([3, 2])
    with c1:
        judul("Tren harga nasional", "Rata-rata mingguan seluruh provinsi terpilih pada tiga jenis pasar")
        s = agregasi(df_m[df_m["provinsi"].isin(provinsi)], "W")
        fig = px.line(s, x="tanggal", y="harga", color="pasar", color_discrete_map=WARNA, labels={"harga": "Harga (Rp)", "tanggal": "", "pasar": ""})
        fig.update_traces(line=dict(width=2.4))
        tampil(fig, 400)
    with c2:
        judul("Sepuluh provinsi termahal", "Rata-rata 30 hari terakhir")
        top = prov_30.tail(10).reset_index()
        fig = px.bar(top, x="harga", y="provinsi", orientation="h", color="harga", color_continuous_scale=["#9db8d9", NAVY],
                     labels={"harga": "Harga (Rp)", "provinsi": ""})
        fig.update_layout(yaxis=dict(categoryorder="total ascending"), coloraxis_showscale=False)
        tampil(fig, 400, "closest")

    judul("Papan komoditas", f"Ringkasan seluruh komoditas di {pasar_nama.lower()} (mengikuti filter periode dan provinsi)")
    b = papan_komoditas(pasar_nama, float(rasio), awal, akhir, tuple(provinsi))
    st.dataframe(b.sort_values("CV (%)", ascending=False), hide_index=True, width="stretch", height=390, column_config={
        "Harga 30 hari (Rp)": st.column_config.NumberColumn(format="Rp %.0f"),
        "Δ 30 hari (%)": st.column_config.NumberColumn(format="%+.1f"),
        "Δ YoY (%)": st.column_config.NumberColumn(format="%+.1f"),
        "CV (%)": st.column_config.ProgressColumn(format="%.1f", min_value=0, max_value=float(max(30, b["CV (%)"].max()))),
        "Tren 26 minggu": st.column_config.LineChartColumn(width="medium"),
    })


def halaman_tren():
    c1, c2, c3 = st.columns([1.2, 1.4, 1.6])
    gran = c1.radio("Granularitas", ["Harian", "Mingguan", "Bulanan"], horizontal=True)
    tampil_pasar = c2.multiselect("Jenis pasar", list(PASAR.values()), default=[pasar_nama])
    acara = c3.multiselect("Penanda peristiwa", ["Ramadan & Idul Fitri", "Natal & Tahun Baru", "Kebijakan"], default=["Ramadan & Idul Fitri"])
    ma = st.select_slider("Jendela rata-rata bergerak (periode)", [3, 7, 14, 30], value=7)
    freq = {"Harian": "D", "Mingguan": "W", "Bulanan": "MS"}[gran]
    s = agregasi(df_m[df_m["provinsi"].isin(provinsi)], freq)
    s = s[s["pasar"].isin(tampil_pasar)]
    fig = go.Figure()
    for p, g in s.groupby("pasar", observed=True):
        g = g.sort_values("tanggal")
        fig.add_trace(go.Scatter(x=g["tanggal"], y=g["harga"], name=p, mode="lines", line=dict(color=WARNA[p], width=2)))
        fig.add_trace(go.Scatter(x=g["tanggal"], y=g["harga"].rolling(ma, min_periods=1).mean(), name=f"MA {ma} – {p}",
                                 mode="lines", line=dict(color=WARNA[p], width=2.4, dash="dash")))
    peristiwa(fig, acara, awal, akhir, slug)
    fig.update_yaxes(title="Harga (Rp)", rangemode="tozero")
    fig.update_xaxes(rangeslider=dict(visible=True, thickness=0.05))
    tampil(fig, 500)

    bln = agregasi(df_f, "MS")
    bln = bln[bln["pasar"] == pasar_nama].sort_values("tanggal").copy()
    bln["mom"] = bln["harga"].pct_change() * 100
    pk, lb = bln.loc[bln["harga"].idxmax()], bln.loc[bln["harga"].idxmin()]
    callout(f"<b>Titik kritis.</b> Rata-rata bulanan tertinggi: <b>{bln_id(pk['tanggal'])}</b> ({rp(pk['harga'])}); terendah: "
            f"<b>{bln_id(lb['tanggal'])}</b> ({rp(lb['harga'])}). Selisih keduanya <b>{num((pk['harga'] / lb['harga'] - 1) * 100,0)}%</b>.")

    a, b = st.columns([3, 2])
    with a:
        judul("Heatmap musiman", f"Rata-rata bulanan {pasar_nama.lower()} (baris: tahun)")
        t = bln.assign(th=bln["tanggal"].dt.year, bl=bln["tanggal"].dt.month).pivot(index="th", columns="bl", values="harga")
        t.columns = [BULAN[i - 1] for i in t.columns]
        fig = px.imshow(t, aspect="auto", color_continuous_scale="YlOrRd", text_auto=".3s", labels=dict(color="Rp"))
        fig.update_layout(coloraxis_showscale=False)
        tampil(fig, 320, "closest")
    with b:
        judul("Indeks musiman", "Rata-rata harga bulan ÷ rata-rata tahun (tahun lengkap saja)")
        full = [y for y, g in bln.groupby(bln["tanggal"].dt.year) if len(g) == 12]
        if full:
            idx = pd.concat([g.set_index("tanggal")["harga"] / g["harga"].mean() for y, g in bln.groupby(bln["tanggal"].dt.year) if y in full])
            ms = (idx.groupby(idx.index.month).mean() - 1) * 100
            fig = go.Figure(go.Bar(x=BULAN, y=ms.values, marker_color=[CORAL if v > 0 else TEAL for v in ms.values]))
            fig.update_yaxes(title="% vs rata-rata tahunan")
            tampil(fig, 320, "closest")
        else:
            st.info("Belum ada tahun dengan 12 bulan lengkap pada periode ini.")

    judul("Ringkasan bulanan")
    tabel = bln.assign(Bulan=bln["tanggal"].map(singkat)).rename(columns={"harga": "Rata-rata (Rp)", "mom": "Δ MoM (%)"})
    st.dataframe(tabel[["Bulan", "Rata-rata (Rp)", "Δ MoM (%)"]].iloc[::-1], hide_index=True, height=300, width="stretch",
                 column_config={"Rata-rata (Rp)": st.column_config.NumberColumn(format="%.0f"), "Δ MoM (%)": st.column_config.NumberColumn(format="%+.1f")})


def halaman_regional():
    nas = prov_30.mean()
    d = prov_30.reset_index()
    d["selisih"] = (d["harga"] / nas - 1) * 100
    judul("Disparitas harga antarprovinsi", "Rata-rata 30 hari terakhir; warna menunjukkan selisih terhadap rata-rata provinsi terpilih")
    fig = px.bar(d, x="provinsi", y="harga", color="selisih", color_continuous_scale="RdBu_r", color_continuous_midpoint=0,
                 labels={"harga": "Harga (Rp)", "provinsi": "", "selisih": "% vs rata-rata"})
    fig.add_hline(y=nas, line_dash="dash", line_color=GREY, annotation_text=f"Rata-rata {rp(nas)}")
    fig.update_xaxes(tickangle=-45)
    tampil(fig, 440, "closest")
    m, r = d.iloc[-1], d.iloc[0]
    callout(f"<b>Insight wilayah.</b> {m['provinsi']} berada <b>{num(m['selisih'],1)}%</b> di atas rata-rata, sedangkan {r['provinsi']} "
            f"<b>{num(abs(r['selisih']),1)}%</b> di bawahnya. Kesenjangan ini diduga terkait biaya logistik dan ketersediaan pasokan, dan perlu diverifikasi dengan data distribusi.")

    judul("Peringkat provinsi", "Harga terkini, perubahan, dan tren 13 minggu terakhir")
    wk = df_f.pivot_table(index="tanggal", columns="provinsi", values="harga", observed=True).resample("W").mean()
    prev = df_f[(df_f["tanggal"] <= t_end - pd.Timedelta(days=30)) & (df_f["tanggal"] > t_end - pd.Timedelta(days=60))].groupby("provinsi", observed=True)["harga"].mean()
    yg = df_f[(df_f["tanggal"] <= t_end - pd.Timedelta(days=365)) & (df_f["tanggal"] > t_end - pd.Timedelta(days=395))].groupby("provinsi", observed=True)["harga"].mean()
    tb = pd.DataFrame({"Provinsi": prov_30.index, "Harga 30 hari (Rp)": prov_30.values})
    tb["Δ 30 hari (%)"] = [(prov_30[p] / prev.get(p, np.nan) - 1) * 100 for p in tb["Provinsi"]]
    tb["Δ YoY (%)"] = [(prov_30[p] / yg.get(p, np.nan) - 1) * 100 for p in tb["Provinsi"]]
    tb["Tren 13 minggu"] = [wk[p].tail(13).tolist() for p in tb["Provinsi"]]
    st.dataframe(tb.iloc[::-1], hide_index=True, width="stretch", height=380, column_config={
        "Harga 30 hari (Rp)": st.column_config.NumberColumn(format="Rp %.0f"),
        "Δ 30 hari (%)": st.column_config.NumberColumn(format="%+.1f"), "Δ YoY (%)": st.column_config.NumberColumn(format="%+.1f"),
        "Tren 13 minggu": st.column_config.LineChartColumn(width="medium")})

    a, b = st.columns(2)
    with a:
        judul("Bandingkan provinsi", "Pilih hingga lima provinsi (rata-rata mingguan)")
        pilih = st.multiselect("Provinsi", provinsi, default=list(prov_30.index[-2:]) + list(prov_30.index[:1]), max_selections=5)
        if pilih:
            s = wk[pilih].reset_index().melt(id_vars="tanggal", var_name="provinsi", value_name="harga")
            tampil(px.line(s, x="tanggal", y="harga", color="provinsi", labels={"harga": "Harga (Rp)", "tanggal": "", "provinsi": ""}), 400)
    with b:
        judul("Sebaran harga harian", "Box plot seluruh periode, urut menurut median")
        urut = df_f.groupby("provinsi", observed=True)["harga"].median().sort_values().index.tolist()
        fig = px.box(df_f.dropna(), x="harga", y="provinsi", category_orders={"provinsi": urut}, color_discrete_sequence=[NAVY],
                     labels={"harga": "Harga (Rp)", "provinsi": ""})
        tampil(fig, 460 if len(urut) < 12 else 800, "closest")

    judul("Heatmap indeks harga provinsi × bulan", "Harga bulanan ÷ median provinsi (1,0 = harga normal provinsi tersebut)")
    mth = df_f.assign(bulan=df_f["tanggal"].dt.to_period("M").dt.to_timestamp()).groupby(["provinsi", "bulan"], observed=True)["harga"].mean().reset_index()
    mth["indeks"] = mth["harga"] / mth.groupby("provinsi", observed=True)["harga"].transform("median")
    hm = mth.pivot(index="provinsi", columns="bulan", values="indeks").loc[urut[::-1]]
    hm.columns = [singkat(c, True) for c in hm.columns]
    fig = px.imshow(hm, aspect="auto", color_continuous_scale="RdBu_r", color_continuous_midpoint=1, labels=dict(color="Indeks"))
    tampil(fig, 420 if len(urut) < 12 else 800, "closest")


def halaman_rantai():
    judul("Rantai pasokan: produsen → pasar tradisional → pasar modern", "Hanya provinsi yang memiliki data pada ketiga jenis pasar")
    p = df_m.pivot_table(index="provinsi", columns="pasar", values="harga", aggfunc="mean", observed=True).dropna()
    if p.shape[0] == 0 or p.shape[1] < 3:
        st.warning("Tidak ada provinsi dengan data lengkap pada ketiga jenis pasar untuk filter ini.")
        return
    p["m1"] = (p["Pasar Tradisional"] / p["Produsen"] - 1) * 100
    p["m2"] = (p["Pasar Modern"] / p["Pasar Tradisional"] - 1) * 100
    p["mt"] = (p["Pasar Modern"] / p["Produsen"] - 1) * 100
    tot = p[["Produsen", "Pasar Tradisional", "Pasar Modern"]].mean()
    k = st.columns(4)
    with k[0]: kpi("Rata-rata harga produsen", rp(tot["Produsen"]), "titik awal", "flat", [], TEAL)
    with k[1]: kpi("Rata-rata pasar tradisional", rp(tot["Pasar Tradisional"]), f"▲ {pct((tot['Pasar Tradisional'] / tot['Produsen'] - 1) * 100)} dari produsen", "up", [], NAVY)
    with k[2]: kpi("Rata-rata pasar modern", rp(tot["Pasar Modern"]), f"▲ {pct((tot['Pasar Modern'] / tot['Pasar Tradisional'] - 1) * 100)} dari tradisional", "up", [], CORAL)
    with k[3]: kpi("Provinsi dianalisis", f"{len(p)}", "data lengkap 3 pasar", "flat", [], GREY)
    st.write("")
    callout(f"<b>Nilai tambah rantai pasok.</b> Harga naik dari <b>{rp(tot['Produsen'])}</b> (produsen) menjadi <b>{rp(tot['Pasar Tradisional'])}</b> "
            f"(tradisional) dan <b>{rp(tot['Pasar Modern'])}</b> (modern). Markup total tertinggi terjadi di <b>{p['mt'].idxmax()}</b> ({num(p['mt'].max(),0)}%). "
            f"Markup mencakup biaya distribusi, margin pedagang, dan kualitas, sehingga bukan semata keuntungan.")
    a, b = st.columns(2)
    with a:
        judul("Jembatan harga antar tahap (waterfall)")
        fig = go.Figure(go.Waterfall(x=["Produsen", "Selisih ke tradisional", "Pasar tradisional", "Selisih ke modern", "Pasar modern"],
                                     measure=["absolute", "relative", "total", "relative", "total"],
                                     y=[tot["Produsen"], tot["Pasar Tradisional"] - tot["Produsen"], 0, tot["Pasar Modern"] - tot["Pasar Tradisional"], 0],
                                     increasing=dict(marker=dict(color=CORAL)), decreasing=dict(marker=dict(color=TEAL)), totals=dict(marker=dict(color=NAVY)),
                                     connector=dict(line=dict(color="#cbd5e1"))))
        fig.update_yaxes(title="Harga (Rp)")
        tampil(fig, 400, "closest")
    with b:
        judul("Markup per tahap per provinsi", "Produsen→Tradisional dan Tradisional→Modern (%)")
        mm = p[["m1", "m2"]].rename(columns={"m1": "Produsen→Tradisional", "m2": "Tradisional→Modern"})
        mm = mm.loc[p["mt"].sort_values().index].reset_index().melt(id_vars="provinsi", var_name="Tahap", value_name="Markup (%)")
        fig = px.bar(mm, x="Markup (%)", y="provinsi", color="Tahap", orientation="h", barmode="stack",
                     color_discrete_map={"Produsen→Tradisional": NAVY, "Tradisional→Modern": CORAL}, labels={"provinsi": ""})
        tampil(fig, 400 if len(p) < 12 else 760, "closest")
    judul("Tren bulanan tiga tahap")
    s = agregasi(df_m[df_m["provinsi"].isin(list(p.index))], "MS")
    tampil(px.line(s, x="tanggal", y="harga", color="pasar", color_discrete_map=WARNA, labels={"harga": "Harga (Rp)", "tanggal": "", "pasar": ""}), 380)


def halaman_volatilitas():
    r = papan_komoditas(pasar_nama, float(rasio), awal, akhir, tuple(provinsi)).sort_values("CV (%)", ascending=False)
    judul("Peta risiko komoditas", f"{pasar_nama}: sumbu X = volatilitas (CV), sumbu Y = perubahan 30 hari terakhir terhadap 30 hari sebelumnya")
    a, b = st.columns([3, 2])
    with a:
        fig = px.scatter(r, x="CV (%)", y="Δ 30 hari (%)", size="Harga 30 hari (Rp)", text="Komoditas", color="CV (%)",
                         color_continuous_scale="YlOrRd", size_max=45)
        fig.add_hline(y=0, line_dash="dot", line_color=GREY)
        fig.update_traces(textposition="top center")
        fig.update_layout(coloraxis_showscale=False)
        tampil(fig, 420, "closest")
    with b:
        fig = px.bar(r.sort_values("CV (%)"), x="CV (%)", y="Komoditas", orientation="h", color="CV (%)", color_continuous_scale=["#9db8d9", NAVY])
        fig.update_layout(coloraxis_showscale=False)
        tampil(fig, 420, "closest")
    top = r.iloc[0]
    callout(f"<b>Komoditas berisiko tertinggi.</b> <b>{top['Komoditas']}</b> paling volatil (CV {num(top['CV (%)'])}%), sedangkan "
            f"<b>{r.iloc[-1]['Komoditas']}</b> paling stabil (CV {num(r.iloc[-1]['CV (%)'])}%). Komoditas ber-CV tinggi perlu prioritas pemantauan dan stabilisasi.")

    judul(f"Volatilitas bergulir 30 hari: {komoditas_nama}", "Simpangan baku ÷ rata-rata pada jendela 30 hari (harga nasional harian)")
    rv = (harian.rolling(30).std() / harian.rolling(30).mean() * 100).dropna()
    fig = go.Figure(go.Scatter(x=rv.index, y=rv.values, mode="lines", fill="tozeroy", line=dict(color=CORAL, width=2), fillcolor="rgba(228,87,46,.10)"))
    fig.update_yaxes(title="CV 30 hari (%)")
    tampil(fig, 320)

    judul("Korelasi antarkomoditas", "Korelasi harga rata-rata mingguan nasional")
    w = {}
    for sl, nm in KOMODITAS.items():
        d = muat_bersih(sl, float(rasio))
        d = d[(d["pasar"] == pasar_nama) & (d["tanggal"] >= awal) & (d["tanggal"] <= akhir) & (d["provinsi"].isin(provinsi))]
        if not d.empty:
            w[nm] = d.groupby("tanggal")["harga"].mean().resample("W").mean()
    fig = px.imshow(pd.DataFrame(w).corr(), color_continuous_scale="RdBu_r", zmin=-1, zmax=1, text_auto=".2f", aspect="auto")
    tampil(fig, 480, "closest")


def halaman_proyeksi():
    try:
        from statsmodels.tsa.holtwinters import ExponentialSmoothing
    except ImportError:
        st.error("Paket statsmodels belum terpasang. Jalankan: pip install statsmodels")
        return
    y = harian.resample("W").mean().interpolate().dropna()
    if len(y) < 60:
        st.warning("Data mingguan kurang dari 60 titik; perluas periode untuk proyeksi.")
        return
    h = st.slider("Horizon proyeksi (minggu)", 4, 16, 8)
    uji = 8
    model = lambda s: ExponentialSmoothing(s, trend="add", damped_trend=True, initialization_method="estimated").fit()
    f_uji = model(y.iloc[:-uji]).forecast(uji)
    a_uji = y.iloc[-uji:]
    mape = float(np.mean(np.abs((a_uji.values - f_uji.values) / a_uji.values)) * 100)
    naive = float(np.mean(np.abs((a_uji.values - y.iloc[-uji - 1]) / a_uji.values)) * 100)
    fit = model(y)
    fc = fit.forecast(h)
    sigma = float(np.std(fit.resid, ddof=1))
    band = 1.96 * sigma * np.sqrt(np.arange(1, h + 1))
    k = st.columns(4)
    with k[0]: kpi("Harga terakhir (mingguan)", rp(y.iloc[-1]), "data aktual", "flat", y.tail(26), NAVY)
    with k[1]: kpi(f"Proyeksi {h} minggu", rp(fc.iloc[-1]), arah_badge((fc.iloc[-1] / y.iloc[-1] - 1) * 100)[0], arah_badge((fc.iloc[-1] / y.iloc[-1] - 1) * 100)[1], fc.values, CORAL)
    with k[2]: kpi("MAPE backtest 8 minggu", f"{num(mape)}%", "model Holt (damped)", "down" if mape < naive else "warn", [], TEAL)
    with k[3]: kpi("MAPE pembanding naif", f"{num(naive)}%", "harga terakhir diulang", "flat", [], GREY)
    st.write("")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=y.index, y=y.values, name="Aktual", line=dict(color=NAVY, width=2.2)))
    fig.add_trace(go.Scatter(x=f_uji.index, y=f_uji.values, name="Backtest", line=dict(color=TEAL, width=2, dash="dot")))
    fig.add_trace(go.Scatter(x=list(fc.index) + list(fc.index[::-1]), y=list(fc.values + band) + list((fc.values - band)[::-1]),
                             fill="toself", fillcolor="rgba(228,87,46,.15)", line=dict(width=0), name="Rentang ±95% (aproksimasi)", hoverinfo="skip"))
    fig.add_trace(go.Scatter(x=fc.index, y=fc.values, name="Proyeksi", line=dict(color=CORAL, width=2.6, dash="dash")))
    fig.update_yaxes(title="Harga (Rp)")
    tampil(fig, 460)
    kesimpulan = "lebih akurat" if mape < naive else "belum lebih akurat"
    callout(f"<b>Evaluasi model.</b> Pada uji {uji} minggu terakhir, MAPE model Holt-damped adalah <b>{num(mape)}%</b> berbanding <b>{num(naive)}%</b> untuk pembanding naif, "
            f"sehingga model <b>{kesimpulan}</b> daripada pembanding. Rentang kepercayaan dihitung dari simpangan baku residu × √horizon (aproksimasi). "
            f"Proyeksi bersifat indikatif dan tidak memodelkan guncangan kebijakan atau cuaca.")
    st.dataframe(pd.DataFrame({"Minggu": [tgl_id(t) for t in fc.index], "Proyeksi (Rp)": fc.values, "Batas bawah (Rp)": fc.values - band, "Batas atas (Rp)": fc.values + band}),
                 hide_index=True, width="stretch", column_config={c: st.column_config.NumberColumn(format="%.0f") for c in ["Proyeksi (Rp)", "Batas bawah (Rp)", "Batas atas (Rp)"]})


def halaman_insights():
    bln = agregasi(df_f, "MS")
    bln = bln[bln["pasar"] == pasar_nama].set_index("tanggal")["harga"]
    full = [y for y, g in bln.groupby(bln.index.year) if len(g) == 12]
    r = papan_komoditas(pasar_nama, float(rasio), awal, akhir, tuple(provinsi))
    st.markdown("### Narasi Data Storytelling")
    st.markdown(f"**Konteks.** Analisis ini memantau harga {komoditas_nama.lower()} di {pasar_nama.lower()} pada {len(provinsi)} provinsi, {tgl_id(awal)} sampai {tgl_id(akhir)}.")
    st.markdown(f"**1. Arah harga.** Harga {'naik' if n30 > a30 else 'turun'} **{num(abs((n30 / a30 - 1) * 100),1)}%** dari awal hingga akhir periode; rata-rata terkini {rp(n30)}.")
    if full:
        idx = pd.concat([bln[bln.index.year == y] / bln[bln.index.year == y].mean() for y in full])
        ms = idx.groupby(idx.index.month).mean()
        st.markdown(f"**2. Pola musiman.** Pada tahun lengkap ({', '.join(map(str, full))}), harga cenderung tertinggi pada **{BULAN[ms.idxmax() - 1]}** ({sgn((ms.max() - 1) * 100,1)}%) "
                    f"dan terendah pada **{BULAN[ms.idxmin() - 1]}** ({sgn((ms.min() - 1) * 100,1)}%) terhadap rata-rata tahunan. Keterkaitan dengan hari besar keagamaan bersifat dugaan dan perlu diuji.")
    st.markdown(f"**3. Kestabilan.** CV **{num(cv,1)}%** (kategori {kat_cv.lower()}). Semakin tinggi CV, semakin besar risiko lonjakan harga.")
    st.markdown(f"**4. Kesenjangan wilayah.** Harga tertinggi di **{prov_30.index[-1]}** dan terendah di **{prov_30.index[0]}** dengan rasio **{num(prov_30.iloc[-1] / prov_30.iloc[0],2)}×**.")
    if not r.empty:
        rr = r.sort_values("CV (%)", ascending=False)
        naik = r.sort_values("Δ 30 hari (%)", ascending=False).iloc[0]
        st.markdown(f"**5. Lintas komoditas.** Paling volatil: **{rr.iloc[0]['Komoditas']}** (CV {num(rr.iloc[0]['CV (%)'],1)}%). Kenaikan 30 hari terbesar: **{naik['Komoditas']}** ({sgn(naik['Δ 30 hari (%)'],1)}%).")
    st.markdown("### Rekomendasi")
    st.markdown("- **Pemerintah/TPID:** memprioritaskan operasi pasar dan pengaturan stok pada bulan dan provinsi dengan harga puncak historis.\n"
                "- **Pelaku usaha/distributor:** menjadwalkan pembelian pada periode harga rendah musiman dan memperkuat distribusi ke provinsi berdisparitas tinggi.\n"
                "- **Konsumen dan peneliti:** menggunakan halaman Rantai Pasokan dan Proyeksi Harga untuk menilai markup dan arah harga jangka pendek.")
    st.markdown("### Batasan analisis")
    st.markdown("- Harga nasional adalah rata-rata sederhana antarprovinsi tanpa pembobotan konsumsi atau populasi.\n"
                "- Data telah melalui imputasi; anomali ekstrem diabaikan berdasarkan ambang rasio median yang dapat diubah.\n"
                "- Analisis bersifat deskriptif; hubungan sebab-akibat memerlukan data tambahan (distribusi, cuaca, kebijakan).")
    st.caption("Narasi dihasilkan otomatis dari filter aktif.")


def halaman_data():
    mentah = muat_mentah(slug)
    mentah = mentah[(mentah["tanggal"] >= awal) & (mentah["tanggal"] <= akhir)]
    st.markdown("#### Kualitas data")
    rows = []
    for p in PASAR.values():
        m, c = mentah[mentah["pasar"] == p], df_all[(df_all["tanggal"] >= awal) & (df_all["tanggal"] <= akhir) & (df_all["pasar"] == p)]
        rows.append({"Pasar": p, "Provinsi": m["provinsi"].nunique(), "Hari tercatat": m["tanggal"].nunique(), "Hari kalender": (akhir - awal).days + 1,
                     "Anomali diabaikan": int(c["harga"].isna().sum() - m["harga"].isna().sum())})
    st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
    st.caption("Anomali = nilai di luar [median/r, median×r] per provinsi dan jenis pasar (r diatur pada filter global). Lonjakan cabai bisa nyata; sesuaikan ambang bila perlu.")
    idx = mentah.index.intersection(df_m.index)
    mm, cc = mentah.loc[idx], df_m.loc[idx]
    an = mm[cc["harga"].isna() & mm["harga"].notna()].copy()
    if not an.empty:
        med = mentah.groupby(["pasar", "provinsi"], observed=True)["harga"].median().rename("median").reset_index()
        an = an.merge(med, on=["pasar", "provinsi"], how="left")
        an["rasio"] = an["harga"] / an["median"]
        st.markdown("#### Daftar anomali terbesar (20 teratas)")
        st.dataframe(an.assign(d=(an["rasio"] - 1).abs()).sort_values("d", ascending=False).head(20)[["tanggal", "provinsi", "pasar", "harga", "median", "rasio"]],
                     hide_index=True, width="stretch", column_config={"harga": st.column_config.NumberColumn(format="%.0f"), "median": st.column_config.NumberColumn(format="%.0f"),
                                                                       "rasio": st.column_config.NumberColumn("rasio ke median", format="%.2f×")})
    st.markdown("#### Pratinjau data (format panjang)")
    st.dataframe(df_f.dropna().head(1000), hide_index=True, width="stretch", height=280)
    c1, c2 = st.columns(2)
    c1.download_button("Unduh data terfilter (CSV)", df_f.dropna().to_csv(index=False).encode("utf-8"), file_name=f"harga_{slug}_{kode_pasar}.csv", mime="text/csv", width="stretch")
    c2.download_button("Unduh ringkasan bulanan (CSV)", agregasi(df_m, "MS").to_csv(index=False).encode("utf-8"), file_name=f"bulanan_{slug}.csv", mime="text/csv", width="stretch")
    st.markdown("#### Kamus data")
    st.table(pd.DataFrame({"Kolom": ["tanggal", "provinsi", "pasar", "harga"],
                           "Keterangan": ["Tanggal harian pencatatan", "Provinsi pencatatan harga", "Jenis pasar (tradisional/modern/produsen)", "Harga per satuan komoditas (Rp)"]}))


{"Overview": halaman_overview, "Tren Harga": halaman_tren, "Analisis Regional": halaman_regional, "Rantai Pasokan": halaman_rantai,
 "Volatilitas & Risiko": halaman_volatilitas, "Proyeksi Harga": halaman_proyeksi, "Business Insights": halaman_insights, "Data Management": halaman_data}[halaman]()

st.markdown('<div class="footer">Indonesia Food Price Intelligence · Dataset: Indonesia PIHPS Food Commodity Prices Dataset (2022–2026) · Dibuat dengan Python, Streamlit, dan Plotly</div>', unsafe_allow_html=True)
