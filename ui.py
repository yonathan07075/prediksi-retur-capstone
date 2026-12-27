"""Komponen antarmuka Pusat Retur."""
from pathlib import Path
from html import escape
import base64
import streamlit as st

def gambar():
    foto = Path(__file__).resolve().parent / 'assets' / 'logistik.jpg'
    return base64.b64encode(foto.read_bytes()).decode('ascii')

def buka(menu):
    st.session_state.menu = menu

def navigasi(nama_model):
    ss = st.session_state
    # Latar mengikuti tema Streamlit, termasuk saat pengguna mengganti mode di perangkat.
    st.markdown("""
    <style>
    [data-testid=stAppViewContainer] {background:rgba(112,142,174,.07)}
    .block-container {max-width:1360px;padding:4rem clamp(1.1rem,2.7vw,2.7rem) 3rem;}
    [data-testid=stSidebar] {background:#11283c}
    [data-testid=stSidebar] [data-testid=stSidebarHeader] {height:3.1rem;min-height:0}
    [data-testid=stSidebar] [data-testid=stSidebarContent] {background:#11283c}
    [data-testid=stSidebar] [data-testid=stSidebarUserContent] {padding:0 1.1rem}
    [data-testid=stSidebar] button {color:#dce6ef!important}
    [data-testid=stSidebar] button:hover {background:#223e57!important}
    [data-testid=stSidebar] [data-testid=stButton] button {height:46px;border:0;border-radius:7px;
        justify-content:flex-start;gap:.75rem;padding:0 .9rem;background:transparent}
    [data-testid=stSidebar] [data-testid=stButton] button p {font-size:.98rem;font-weight:500;color:inherit}
    [data-testid=stSidebar] [data-testid=stButton] button[kind=primary] {background:#294661;color:white!important;box-shadow:inset 3px 0 #ffac55}
    [data-testid=stSidebar] [data-testid=stButton] button[kind=primary] [data-testid=stIconMaterial] {color:#ffb567}
    .logo-retur {display:flex;align-items:center;gap:.7rem;color:#fff;font-weight:720;font-size:1.43rem;letter-spacing:-.055em;padding:0 .6rem 1.35rem}
    .logo-retur svg {width:34px;height:36px}
    .nav-info {border-top:1px solid #365064;padding:1.3rem .85rem;color:#b1c4d5;font-size:.88rem;line-height:1.7;margin-top:1.4rem}
    .nav-info b {display:block;font-size:.96rem;color:white;font-weight:560}
    h1 {padding:0!important;letter-spacing:-.037em;font-size:clamp(1.5rem,2.2vw,2rem)!important;line-height:1.25!important}
    h2,h3 {letter-spacing:-.02em}
    h3 {font-size:1.25rem!important}
    .pendahuluan {margin:.28rem 0 .45rem;opacity:.8;font-size:.97rem}
    .st-key-formulir,.st-key-laporan {border:1px solid color-mix(in srgb,currentColor 17%,transparent);border-radius:11px;box-shadow:0 2px 5px #10203906; background:transparent}
    .st-key-formulir {padding:1.25rem 1.4rem;container-type:inline-size}
    .st-key-formulir hr {margin:.45rem 0}
    .st-key-formulir [data-testid=stWidgetLabel] p {font-size:.90rem;font-weight:500}
    .st-key-formulir [data-baseweb=select]>div,.st-key-formulir [data-testid=stNumberInputContainer] {border-radius:6px;border-color:color-mix(in srgb,currentColor 17%,transparent)}
    .st-key-laporan {padding:0 0 1.15rem;overflow:hidden}
    .st-key-laporan [data-testid=stButton] {padding:0 1.15rem}
    .st-key-laporan [data-testid=stButton] button,.st-key-laporan [data-testid=stButton] button p {font-weight:600}
    [data-testid=stMain] button {border-radius:7px}
    [data-testid=stMain] button[kind=primary] {background:#1854a4;color:white;border-color:#1854a4;min-height:44px}
    [data-testid=stMain] button[kind=primary]:hover {background:#103f81}
    [data-testid=stMain] button[kind=primary] p {color:white}
    .judul-bagian {font-size:1.1rem;font-weight:650;letter-spacing:-.02em;display:flex;gap:.62rem;align-items:center}
    .judul-bagian svg {width:21px;height:21px;color:#4785d4}
    .foto-truk {width:100%;display:block;object-fit:cover;aspect-ratio:1.96;max-height:235px;border-radius:10px 10px 0 0}
    .isi-skor {padding:1.1rem 1.2rem .1rem}
    .muted {font-size:.89rem;opacity:.78}
    .utama-skor {font-size:1.27rem;font-weight:680;letter-spacing:-.025em;display:flex;align-items:baseline;line-height:1.3;gap:.55rem;margin:.33rem 0 1.1rem}
    .utama-skor::before {content:"";flex:none;width:10px;height:10px;border-radius:50%;background:var(--accent)}
    .pasangan {display:flex;align-items:baseline;justify-content:space-between;gap:.56rem;font-size:.92rem}
    .pasangan b {font-weight:600;text-align:right}
    .pasangan .angka {font-size:1.42rem;letter-spacing:-.03em;font-variant-numeric:tabular-nums}
    .pengukur {height:8px;position:relative;border-radius:3px;background:color-mix(in srgb,currentColor 11%,transparent);margin:.6rem 0 .35rem}
    .pengukur span {display:block;background:var(--accent);height:100%;border-radius:3px}
    .pengukur:after {position:absolute;top:-4px;left:50%;width:1.5px;height:16px;content:'';background:currentColor}
    .skala {display:flex;justify-content:space-between;font-size:.78rem;opacity:.78}
    .rincian {border-top:1px solid color-mix(in srgb,currentColor 16%,transparent);padding-top:.7rem;margin-top:1rem}
    .rincian .pasangan {padding:.29rem 0}
    .rincian .pasangan span {opacity:.82}
    .catat {font-size:.85rem;line-height:1.48;opacity:.8;margin-top:.9rem}
    .skenario {border-radius:10px;border:1px solid color-mix(in srgb,currentColor 20%,transparent);padding-bottom:1rem}
    [data-testid=stMetricValue] {font-size:1.6rem}
    @media(min-width: 900px){
        [data-testid=stSidebar][data-collapsed=false] {min-width:229px!important;max-width:256px!important;width:18vw!important}
    }
    @container(max-width:485px){
        .st-key-formulir [data-testid=stColumn] {min-width:calc(50% - .55rem)}
    }
    @media(max-width:1050px) {
        .block-container {padding-inline:1.2rem}
        .st-key-formulir {padding:1rem}
        .isi-skor {padding:1rem}
        .pasangan {flex-wrap:wrap;gap:.12rem .4rem}
    }
    @media(max-width: 800px){
        .block-container {padding:3.8rem 1rem 2rem}
        .st-key-laporan .rincian {display:none}
        .utama-skor {margin-bottom:.35rem}
        .st-key-laporan .isi-skor {padding-bottom:0}
        .st-key-laporan .catat {margin-top:.5rem}
    }

    [data-testid=stSidebar] button[kind=headerNoPadding] span {color:#c6d9ec!important}
    [data-testid=stSidebar] [data-testid=stButton] button>div {justify-content:flex-start!important}
    [data-testid=stSidebar] [data-testid=stButton] button>div>span {gap:.52rem}
    [data-testid=stSidebarContent] div:has(.logo-retur) {padding-inline:0!important}
    [data-testid=stSidebarContent] div[data-testid=stVerticalBlock]:has(.logo-retur) {padding-inline:.45rem!important}
    [data-testid=stSidebarContent] .logo-retur {font-size:1.29rem;white-space:nowrap}
    [data-testid=stSidebarContent] .logo-retur svg {flex:none}
    [data-testid=stSidebarContent] button p {white-space:nowrap}
    .st-key-laporan img.foto-truk {width:100%!important;object-fit:cover!important;display:block!important}
    .st-key-laporan [data-testid=stMarkdownContainer] p:has(img.foto-truk) {width:100%!important;max-width:none!important;margin:0!important}
    [data-testid=stSidebar] [data-testid=stSidebarUserContent] {padding-inline:0!important}
    .st-key-formulir .st-key-pelanggan {display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1rem;}
    .st-key-laporan p:has(.foto-truk) {margin:0}
    .st-key-formulir,.st-key-laporan {background-color:rgba(255,255,255,.032);backdrop-filter:brightness(1.06)}
    @container(max-width:515px) {
        .st-key-formulir .st-key-pelanggan {grid-template-columns:repeat(2,minmax(0,1fr))}
    }
    @container(max-width:310px) {
        .st-key-formulir .st-key-pelanggan {grid-template-columns:minmax(0,1fr)}
        .st-key-formulir [data-testid=stColumn] {min-width:100%}
    }
    @media(max-width:1010px){
        .st-key-kerja > [data-testid=stLayoutWrapper] > [data-testid=stHorizontalBlock] {flex-direction:column-reverse!important}
        .st-key-kerja > [data-testid=stLayoutWrapper] > [data-testid=stHorizontalBlock]>[data-testid=stColumn] {width:100%!important;flex:auto!important}
        .st-key-laporan img.foto-truk {height:155px!important;aspect-ratio:auto!important;object-position:50% 59%}
        .st-key-laporan .rincian {display:none}
        .st-key-laporan .utama-skor {margin-bottom:.25rem}
    }
    </style>
    """, unsafe_allow_html=True)
    with st.sidebar:
        st.markdown("""<div class="logo-retur"><svg viewBox="0 0 36 36" fill="none" stroke="#ffaf59" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10 18 2 33 10 18 18Z M3 10V26L18 34V18 M18 34L23 31.3 M33 10V17 M10.5 6 25.5 14"/><path stroke="white" d="M23 22h6a5 5 0 0 1 0 10h-1 M26 19l-3 3 3 3"/></svg>Pusat Retur</div>""",unsafe_allow_html=True)
        with st.container(gap="xsmall"):
            for nama, ikon in [("Prediksi","inventory_2"),("Simulasi","tune"),("Riwayat","history"),("Evaluasi model","bar_chart")]:
                st.button(nama, key="nav_"+ikon, icon=f":material/{ikon}:", on_click=buka, args=(nama,),
                          type="primary" if ss.menu==nama else "secondary",width="stretch")
        st.markdown(f'<div class="nav-info">Model prediksi<b>{nama_model}</b></div>',unsafe_allow_html=True)


def judul(nama, deskripsi):
    st.markdown(f'<h1>{nama}</h1><div class="pendahuluan">{deskripsi}</div>',unsafe_allow_html=True)

def bagian(ikon, nama):
    garis = {
        'pelanggan':'<circle cx="12" cy="7" r="4"/><path d="M4 21v-2a6 6 0 0 1 6-6h4a6 6 0 0 1 6 6v2"/>',
        'produk':'<path d="M2 7 12 2 22 7 12 12Z M2 7v10l10 5 10-5V7 M12 12v10 M7 4.5l10 5"/>',
        'kirim':'<path d="M3 17H1V5h13v12H8 M14 9h5l4 5v3h-2 M14 17h2"/><circle cx="5.5" cy="18" r="2.5"/><circle cx="18.5" cy="18" r="2.5"/>'
    }
    st.markdown(f'<div class="judul-bagian" role="heading" aria-level="2"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">{garis[ikon]}</svg>{nama}</div>',unsafe_allow_html=True)

terjemahan = {
    'consumer':'Konsumen', 'small business':'Usaha kecil', 'enterprise':'Perusahaan',
    'low':'Rendah', 'normal':'Normal', 'high':'Tinggi', 'urgent':'Mendesak',
    'small':'Kecil', 'medium':'Sedang', 'large':'Besar', 'oversized':'Ekstra besar',
    'electronics':'Elektronik', 'fashion':'Busana', 'home & kitchen':'Rumah & dapur',
    'grocery':'Kebutuhan harian', 'beauty':'Kecantikan', 'sports & fitness':'Olahraga',
    'books':'Buku', 'toys':'Mainan','health & personal care':'Kesehatan & perawatan',
    'office supplies':'Perlengkapan kantor', 'automotive':'Otomotif', 'pet supplies':'Hewan peliharaan',
    'credit card':'Kartu kredit','debit card':'Kartu debit','paypal':'PayPal',
    'cash on delivery':'Bayar di tempat', 'digital wallet':'Dompet digital',
    'bank transfer':'Transfer bank', 'standard':'Standar', 'express':'Ekspres',
    'same day':'Hari yang sama','international':'Internasional', 'economy':'Ekonomi',
    'app push':'Notifikasi aplikasi', 'phone':'Telepon','email':'Email','sms':'SMS'
}

def teks(v):
    return terjemahan.get(v, str(v).title())

def usia_label(v):
    return {0:"Kurang dari 1 bulan",21:"Lebih dari 20 bulan"}.get(v,f"{v} bulan")

def kartu(label, kelas, skor, baris=None):
    warna = "#e68a2a" if kelas else "#14977e"
    status = "Diprediksi retur" if kelas else "Diprediksi tidak retur"
    nilai = f"{skor:.3f}".replace(".",",")
    if baris is not None:
        info = [("Tujuan",teks(baris["customer_city"])),("Produk",teks(baris["product_category"])),
                ("Pengiriman",teks(baris["shipping_method"])),("Estimasi",str(baris["promised_delivery_days"])+" hari")]
        rincian = "".join(f'<div class="pasangan"><span>{k}</span><b>{escape(v)}</b></div>' for k,v in info)
        akhir = f'<div class="rincian">{rincian}</div><div class="catat">Skor menunjukkan kecenderungan model, bukan persentase peluang retur.</div>'
        awal = f'<img class="foto-truk" src="data:image/jpeg;base64,{gambar()}" alt="Armada truk di area bongkar muat gudang">'
    else:
        awal,akhir = '<div class="skenario">',''
    html = f"""{awal}<div class="isi-skor" style="--accent:{warna}">
    <div class="muted">{escape(label)} &nbsp;·&nbsp; Kelas {int(kelas)}</div>
    <div class="utama-skor">{status}</div>
    <div class="pasangan"><span>Skor retur</span><b class="angka">{nilai}</b></div>
    <div class="pengukur"><span style="width:{float(skor)*100:.4f}%"></span></div>
    <div class="skala"><span>0</span><span>Ambang 0,5</span><span>1</span></div>
    {akhir}</div>"""
    st.markdown(html + ("</div>" if baris is None else ""), unsafe_allow_html=True)

