"""Aplikasi Streamlit untuk klasifikasi pengajuan retur saat pemesanan."""
from pathlib import Path
import sys
import joblib
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from preprocessing import FITUR, KATEGORI

st.set_page_config(page_title='Prediksi retur pesanan', page_icon='📦', layout='wide')

@st.cache_resource
def muat():
    return joblib.load(ROOT / 'model_retur.joblib')

pipe = muat()
pengklasifikasi = pipe.named_steps['model']
nama_model = {'DecisionTreeClassifier':'Decision Tree', 'RandomForestClassifier':'Random Forest',
              'VotingClassifier':'Voting Classifier'}[type(pengklasifikasi).__name__]
encoder = pipe.named_steps['fitur'].named_transformers_['kategori'].steps[-1][1]
pilihan = dict(zip(KATEGORI, encoder.categories_))

# Formulir mengikuti tema Streamlit. Hanya banner dan tombol memakai warna tetap.
st.markdown("""
<style>
.block-container {max-width:1120px; padding:4.1rem 2rem 2.5rem}
.retur-banner {
    position:relative; overflow:hidden; isolation:isolate;
    padding:1.45rem 1.8rem; border-radius:18px;
    background:linear-gradient(115deg,#10263d 12%,#124354 75%,#095d60);
    color:#ffffff;
}
.retur-banner .tag {
    font-size:.74rem; font-weight:700; letter-spacing:.15em;
    color:#94f2da; display:flex; align-items:center; gap:.65rem;
}
.retur-banner .tag::before {
    content:""; width:24px; height:3px; background:#6ee7c6; border-radius:3px;
}
.retur-banner h1 {
    color:#fff !important; font-size:clamp(1.65rem,3.2vw,2.15rem) !important;
    letter-spacing:-.035em; line-height:1.2; padding:.5rem 0 .4rem !important;
}
.retur-banner .teks {color:#e0f0f5; font-size:.98rem; line-height:1.55; max-width:80%}
.retur-banner svg {
    position:absolute; right:3%; top:50%; transform:translateY(-50%);
    height:84%; width:auto; z-index:-1;
}
.st-key-pesanan {
    background:transparent; border-radius:18px; padding:1.35rem 1.65rem 1.6rem;
    border:1px solid color-mix(in srgb,currentColor 22%,transparent);
}
.st-key-pesanan [data-testid="stWidgetLabel"] p {
    font-size:.925rem; font-weight:550; line-height:1.4;
}
.st-key-pesanan hr {margin:.35rem 0}
.retur-bagian {
    display:flex; gap:.7rem; align-items:center;
    font-weight:700; line-height:1.3; letter-spacing:-.015em; font-size:1.14rem;
}
.retur-bagian span {
    display:inline-grid; place-items:center; border-radius:9px;
    background:#ccf4eb; color:#06574f; font-size:.82rem; font-weight:750;
    letter-spacing:.02em; min-width:2rem; height:2rem;
}

[data-testid="stBaseButton-primary"] {background:#00695f!important;border-color:#00695f!important;color:white!important;min-height:44px}
[data-testid="stBaseButton-primary"]:hover {background:#00564e!important}
[data-testid="stTabs"] [role="tab"] p {font-weight:600;font-size:.96rem}
[data-testid="stMetricValue"] {font-size:1.6rem}
.hasil {border:1px solid #8dd9c7; background:#e1f8f1;color:#064e46;border-radius:15px;padding:1rem 1.25rem;}
.hasil.ya {background:#fff3dc;color:#753e09;border-color:#eeb970}
.hasil small {font-weight:700;letter-spacing:.09em;font-size:.74rem}
.hasil strong {display:block;font-size:1.32rem;line-height:1.4;margin:.35rem 0}
.jalur {height:8px;border-radius:8px;background:#0002;position:relative;margin:.75rem 0}
.jalur i {display:block;height:100%;border-radius:8px;background:currentColor}
.jalur:after {content:"";position:absolute;left:50%;width:2px;top:-3px;bottom:-3px;background:currentColor}
@media(max-width:850px) {
    .block-container {padding:3.8rem 1rem 2rem}
    .retur-banner svg {display:none}
    .retur-banner .teks {max-width:100%}
    .retur-banner, .st-key-pesanan {padding:1.15rem}
    .st-key-pesanan [data-testid="stColumn"] {min-width:min(100%, 235px)}
}
</style>
<div class="retur-banner">
    <div class="tag">E-COMMERCE &nbsp; / &nbsp; ANALISIS PESANAN</div>
    <h1>Prediksi pengajuan retur</h1>
    <div class="teks">Ubah data pesanan untuk melihat prediksi langsung. Bandingkan dua skenario atau simpan hasilnya.</div>
    <svg viewBox="0 0 160 140" aria-hidden="true" fill="none" stroke="#8ce4ce" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="80" cy="70" r="65" fill="#66ddc7" fill-opacity=".08" stroke="none"/>
        <path d="M40 49 80 29 120 49 80 69Z M40 49V93L80 114V69 M80 114L93 107 M120 49V70 M60 39L100 59V72"/>
        <path d="M101 86H122Q144 86 144 103T122 120H113 M112 75 101 86 112 97" stroke="#fff" stroke-width="4"/>
    </svg>
</div>
""", unsafe_allow_html=True)

def bagian(nomor, judul):
    st.markdown(
        f'<div class="retur-bagian" role="heading" aria-level="2"><span>{nomor}</span>{judul}</div>',
        unsafe_allow_html=True,
    )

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
def pilih(k, judul, awal):
    opsi = list(pilihan[k])
    return st.selectbox(judul, opsi, index=opsi.index(awal) if awal in opsi else 0,
                        format_func=lambda v: terjemahan.get(v,v.title()), key=k+suffix)

def usia_label(v):
    if v == 0:
        return 'Kurang dari 1 bulan'
    if v == 21:
        return 'Lebih dari 20 bulan'
    return f'{v} bulan'

ss = st.session_state
ss.setdefault("awal", 16.3)
ss.setdefault("versi", 0)
ss.setdefault("riwayat", [])

def contoh(angka):
    ss.awal = angka
    ss.versi += 1

def prediksi(tabel):
    x = pd.DataFrame(tabel).loc[:, FITUR]
    return pipe.predict(x), pipe.predict_proba(x)[:, 1]

def kartu(label, kelas, skor):
    status = "Diprediksi mengajukan retur" if kelas else "Diprediksi tidak mengajukan retur"
    nilai = f"{skor:.3f}".replace(".", ",")
    st.markdown(f"""
    <div class="hasil {'ya' if kelas else ''}">
    <small>{label} &nbsp; · &nbsp; KELAS {int(kelas)}</small>
    <strong>{status}</strong>
    <div class="jalur"><i style="width:{float(skor)*100:.3f}%"></i></div>
    Skor retur <b>{nilai}</b> dari 1</div>""", unsafe_allow_html=True)

def simpan(sumber, baris, kelas, skor):
    ss.riwayat.insert(0, {"No": len(ss.riwayat)+1, "Sumber": sumber,
        "Prediksi": "Retur" if kelas else "Tidak retur", "Skor":round(float(skor),5), **baris})
    st.toast("Prediksi tersimpan di Riwayat.", icon="✅")

catatan = "Garis tengah menunjukkan skor 0,5. Skor ini bukan persentase peluang aktual. Keputusan retur tetap perlu ditinjau."
utama, banding, histori, evaluasi = st.tabs(["Prediksi", "Simulasi", "Riwayat", "Evaluasi"])
suffix = "_" + str(ss.versi)
data = {}
with utama:
    with st.container(horizontal=True, vertical_alignment="center"):
        st.button("Contoh 11%",on_click=contoh,args=(11.0,),help="Gunakan data contoh dengan kenaikan nilai 11%.")
        st.button("Contoh 30%",on_click=contoh,args=(30.0,),help="Gunakan data contoh dengan kenaikan nilai 30%.")
        st.button("Reset input",icon=":material/restart_alt:",on_click=contoh,args=(16.3,))
    ringkasan = st.container()
with utama, st.container(key="pesanan", border=True):
    bagian('01', 'Pelanggan')
    a, b, c = st.columns(3)
    with a:
        data['customer_city'] = pilih('customer_city', 'Kota pelanggan', 'singapore')
        data['preferred_contact_channel'] = pilih('preferred_contact_channel','Kanal kontak','email')
    with b:
        data['customer_segment'] = pilih('customer_segment', 'Segmen pelanggan','consumer')
        data['estimated_monthly_spend_usd'] = st.number_input('Estimasi belanja bulanan (USD)', min_value=0.0, key="belanja"+suffix, value=315.0, step=10.0)
    with c:
        data['account_age_months'] = st.selectbox('Usia akun', list(range(22)), key="usia"+suffix, index=8, format_func=usia_label)
        data['payment_method'] = pilih('payment_method', 'Metode pembayaran', 'credit card')
    st.divider()
    bagian('02', 'Produk dan nilai pesanan')
    a,b,c,d = st.columns(4)
    with a:
        data['product_category'] = pilih('product_category','Kategori produk','electronics')
    with b:
        data['package_size'] = pilih('package_size', 'Ukuran paket','medium')
    with c:
        data['product_weight_kg'] = st.number_input('Berat produk (kg)', min_value=0.01, key="berat"+suffix, value=1.0, step=0.1)
    with d:
        data['order_amount_hike_pct'] = st.number_input('Kenaikan nilai (%)', min_value=11.0, max_value=30.0, key="kenaikan"+suffix, value=ss.awal, step=0.1,
           help='Persentase kenaikan nilai pesanan sesuai kolom order_amount_hike_pct. Data contoh memiliki rentang 11–30%.')
    st.divider()
    bagian('03', 'Pengiriman')
    a,b,c,d = st.columns(4)
    with a:
        data['order_priority'] = pilih('order_priority', 'Prioritas pesanan', 'normal')
    with b:
        data['shipping_method'] = pilih('shipping_method','Metode pengiriman','standard')
    with c:
        data['promised_delivery_days'] = st.number_input('Estimasi kirim (hari)', min_value=0, max_value=15, key="hari"+suffix, value=5, step=1)
    with d:
        data['locker_distance_km'] = st.number_input('Jarak loker (km)', min_value=0.0, key="jarak"+suffix, value=3.3, step=0.1,
                                                      help='Jarak menuju loker pengambilan paket.')

kelas, skor = prediksi([data])
with ringkasan:
    kartu("PESANAN AKTIF", kelas[0], skor[0])
    st.caption(catatan)
with utama:
    st.button("Simpan prediksi ke riwayat", icon=":material/bookmark_add:", type="primary",
              width="stretch", on_click=simpan, args=("Pesanan",data,kelas[0],skor[0]))
    st.caption("Tekan Enter atau klik di luar kolom setelah mengetik angka. Tombol contoh mengisi ulang seluruh formulir.")

with banding:
    st.subheader("Bandingkan dua pesanan")
    st.write("A mengikuti tab Prediksi. Geser satu fitur untuk membuat skenario B. Tiga belas fitur lainnya tetap sama.")
    opsi = {
        "Kenaikan nilai (%)": ("order_amount_hike_pct",11.0,30.0,0.1,30.0),
        "Estimasi kirim (hari)": ("promised_delivery_days",0,15,1,2),
        "Usia akun (bulan)": ("account_age_months",0,21,1,16),
    }
    fitur = st.selectbox("Fitur yang diubah",list(opsi))
    kolom, rendah, tinggi, langkah, default = opsi[fitur]
    awal = data[kolom]
    akhir = st.slider("Nilai untuk B",rendah,tinggi,default,langkah,key="sim_"+kolom)
    if kolom=="account_age_months":
        st.caption("0 berarti kurang dari satu bulan. 21 berarti lebih dari 20 bulan.")
    alternatif = {**data,kolom:akhir}
    k, s = prediksi([data,alternatif])
    for i, (panel, nilai) in enumerate(zip(st.columns(2),[awal,akhir])):
        with panel:
            nama = usia_label(nilai) if kolom=="account_age_months" else f"{nilai:g}"
            kartu(f"{'AB'[i]} · {fitur.upper()} {nama}",k[i],s[i])
    beda = s[1]-s[0]
    st.write(f"**Perubahan skor B terhadap A**  {beda:+.3f}".replace(".",",") +
             (" · Kelas berubah" if k[0]!=k[1] else " · Kelas tetap"))
    st.button("Simpan skenario B", on_click=simpan,args=("Simulasi B",alternatif,k[1],s[1]),disabled=awal==akhir)
    st.divider()
    st.markdown("#### Skor retur pada berbagai nilai")
    import altair as alt
    titik = sorted(set([round(rendah+i*langkah,2) for i in range(round((tinggi-rendah)/langkah)+1)] + [awal,akhir]))
    _, garis = prediksi([{**data, kolom:t} for t in titik])
    df_plot = pd.DataFrame({"Nilai":titik,"Skor":garis})
    grafik = alt.Chart(df_plot).encode(x=alt.X("Nilai:Q",title=fitur,scale=alt.Scale(zero=False)),
               y=alt.Y("Skor:Q",title="Skor retur",scale=alt.Scale(domain=[0,1])),
               tooltip=[alt.Tooltip("Nilai:Q",title=fitur),alt.Tooltip("Skor:Q",format=".3f")])
    titik_ab = alt.Chart(pd.DataFrame({"Nilai":[awal,akhir],"Skor":s,"Pesanan":["A","B"]})).mark_circle(size=130).encode(
        x="Nilai:Q",y="Skor:Q", color=alt.Color("Pesanan:N",scale=alt.Scale(range=["#5084ed","#e58a24"])),
        tooltip=["Pesanan","Nilai",alt.Tooltip("Skor",format=".3f")])
    batas=alt.Chart(pd.DataFrame({"b":[0.5]})).mark_rule(color="#9298a0",strokeDash=[5,5]).encode(y="b:Q")
    st.altair_chart((batas+grafik.mark_line(color="#0eac99",strokeWidth=3)+titik_ab).properties(height=250),width="stretch")
    st.caption("Arahkan kursor ke grafik untuk membaca skor. Perubahan skor menggambarkan respons model, bukan hubungan sebab akibat.")

with histori:
    st.subheader("Riwayat sesi ini")
    st.caption("Hanya prediksi yang kamu simpan yang tampil di sini. Unduh sebelum memuat ulang atau menutup halaman.")
    if not ss.riwayat:
        st.info("Belum ada data. Buka Prediksi atau Simulasi, lalu tekan tombol simpan.")
    else:
        tabel = pd.DataFrame(ss.riwayat)
        kategori = st.radio("Filter prediksi",["Semua","Retur","Tidak retur"],horizontal=True)
        hasil = tabel if kategori=="Semua" else tabel[tabel.Prediksi==kategori]
        st.caption(f"Menampilkan {len(hasil)} dari {len(tabel)} prediksi")
        st.dataframe(hasil, hide_index=True, width="stretch",column_config={
            "Skor":st.column_config.ProgressColumn("Skor",min_value=0,max_value=1,format="%.3f"),
            "customer_city":"Kota","product_category":"Produk","order_amount_hike_pct":"Kenaikan (%)"})
        st.download_button("Unduh hasil filter (CSV)",hasil.to_csv(index=False).encode("utf-8-sig"),
                           "riwayat_retur.csv","text/csv",disabled=hasil.empty,icon=":material/download:")
        with st.expander("Hapus semua riwayat"):
            st.write("Semua prediksi yang tersimpan di sesi ini akan dihapus, termasuk yang tidak terlihat karena filter.")
            st.button("Ya, hapus semua",on_click=ss.riwayat.clear)

with evaluasi:
    st.subheader("Kinerja model pada data uji")
    st.caption("Hasil tetap dari notebook Retur Capstone · 3.832 profil uji · 958 pengajuan aktual. Angka ini tidak berubah saat formulir diedit.")
    metrik = ["Accuracy","Precision","Recall","F1-score"]
    nilai_uji = pd.DataFrame([
        [67.85,40.64,62.11,49.13],[65.11,39.01,70.25,50.17],[62.08,36.77,71.82,48.64]
    ], index=["Decision Tree","Random Forest","Voting"],columns=metrik)
    st.markdown("#### Random Forest setelah tuning")
    for panel, m in zip(st.columns(4),metrik):
        panel.metric(m,f"{nilai_uji.loc['Random Forest',m]:.2f}%".replace(".",","),border=True)
    st.write("Model menemukan 673 dari 958 pengajuan. Sebanyak 285 pengajuan terlewat dan 1.052 pesanan tanpa pengajuan ikut ditandai.")
    st.markdown("#### Bandingkan model setelah tuning")
    pilihan_m = st.radio("Metrik (%)",metrik,index=3,horizontal=True)
    for nama, persen in nilai_uji[pilihan_m].sort_values(ascending=False).items():
        st.progress(persen/100,text=f"{nama}  ·  {persen:.2f}%".replace(".",","))
    st.caption({"Accuracy":"Proporsi seluruh prediksi yang benar.","Precision":"Dari prediksi retur, berapa yang benar-benar mengajukan retur?",
                "Recall":"Dari semua pengajuan aktual, berapa yang berhasil ditemukan?","F1-score":"Rata-rata harmonik precision dan recall untuk kelas retur."}[pilihan_m])
    st.write("Random Forest dipilih berdasarkan rata-rata F1 validasi silang tertinggi (50,38%). Data uji digunakan untuk evaluasi setelah pemilihan model.")
