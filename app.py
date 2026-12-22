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

st.markdown("""
<style>
.block-container {max-width:1100px; padding-top:3.2rem; padding-bottom:2rem}
[data-testid="stForm"] {background:white; border:1px solid #D9E3E9; border-radius:16px; padding:1.4rem 1.6rem}
.atas {font-size:.76rem; letter-spacing:.15em; font-weight:750; color:#00776C; margin:.25rem 0 0}
h1 {letter-spacing:-.04em; font-size:2.35rem !important; padding-top:0.2rem !important}
h3 {font-size:1.11rem !important; letter-spacing:-.015em}
[data-testid="stBaseButton-primaryFormSubmit"] {min-height:44px}
</style>
""", unsafe_allow_html=True)
st.markdown('<div class="atas">E-COMMERCE &nbsp; / &nbsp; ANALISIS PESANAN</div>', unsafe_allow_html=True)
st.title('Prediksi pengajuan retur')
st.write('Masukkan informasi yang tersedia saat pemesanan. Angka dan pilihan awal adalah contoh.')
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
                        format_func=lambda v: terjemahan.get(v,v.title()), key=k)

def usia_label(v):
    if v == 0:
        return 'Kurang dari 1 bulan'
    if v == 21:
        return 'Lebih dari 20 bulan'
    return f'{v} bulan'

data = {}
with st.form('pesanan'):
    st.subheader('01  ·  Pelanggan')
    a, b, c = st.columns(3)
    with a:
        data['customer_city'] = pilih('customer_city', 'Kota pelanggan', 'singapore')
        data['preferred_contact_channel'] = pilih('preferred_contact_channel','Kanal kontak','email')
    with b:
        data['customer_segment'] = pilih('customer_segment', 'Segmen pelanggan','consumer')
        data['estimated_monthly_spend_usd'] = st.number_input('Estimasi belanja bulanan (USD)', min_value=0.0, value=315.0, step=10.0)
    with c:
        data['account_age_months'] = st.selectbox('Usia akun', list(range(22)), index=8, format_func=usia_label)
        data['payment_method'] = pilih('payment_method', 'Metode pembayaran', 'credit card')
    st.divider()
    st.subheader('02  ·  Produk dan nilai pesanan')
    a,b,c,d = st.columns(4)
    with a:
        data['product_category'] = pilih('product_category','Kategori produk','electronics')
    with b:
        data['package_size'] = pilih('package_size', 'Ukuran paket','medium')
    with c:
        data['product_weight_kg'] = st.number_input('Berat produk (kg)', min_value=0.01, value=1.0, step=0.1)
    with d:
        data['order_amount_hike_pct'] = st.number_input('Kenaikan nilai (%)', min_value=11.0, max_value=30.0, value=16.3, step=0.1,
           help='Persentase kenaikan nilai pesanan sesuai kolom order_amount_hike_pct. Data contoh memiliki rentang 11–30%.')
    st.divider()
    st.subheader('03  ·  Pengiriman')
    a,b,c,d = st.columns(4)
    with a:
        data['order_priority'] = pilih('order_priority', 'Prioritas pesanan', 'normal')
    with b:
        data['shipping_method'] = pilih('shipping_method','Metode pengiriman','standard')
    with c:
        data['promised_delivery_days'] = st.number_input('Estimasi kirim (hari)', min_value=0, max_value=15, value=5, step=1)
    with d:
        data['locker_distance_km'] = st.number_input('Jarak loker (km)', min_value=0.0, value=3.3, step=0.1,
                                                      help='Jarak menuju loker pengambilan paket.')
    kirim = st.form_submit_button('Prediksi pengajuan retur', type='primary', width='stretch')

if kirim:
    baris = pd.DataFrame([data])[FITUR]
    hasil = int(pipe.predict(baris)[0])
    if hasil:
        st.warning('Kelas 1 · Pelanggan diprediksi mengajukan retur.')
    else:
        st.success('Kelas 0 · Pelanggan diprediksi tidak mengajukan retur.')
    if hasattr(pengklasifikasi, 'predict_proba'):
        skor = float(pipe.predict_proba(baris)[0, 1])
        st.progress(max(0.0, min(1.0, skor)), text=f'Skor model untuk kelas retur  ·  {skor:.3f}')
        st.caption('Skor 0–1 menunjukkan kecenderungan model terhadap kelas retur. Skor ini belum dikalibrasi sebagai peluang aktual.')
    st.caption('Hasil berlaku untuk isian terakhir yang dikirim. Tekan tombol prediksi lagi jika isian berubah.')

with st.expander('Cara membaca hasil'):
    st.write(f'Model {nama_model} memakai 14 fitur pesanan. Kelas 1 berarti ada prediksi pengajuan retur, sedangkan kelas 0 berarti tidak ada prediksi pengajuan.')
    st.write('Model dilatih dengan penyeimbangan kelas. Prediksi dapat keliru dan tidak menentukan persetujuan atau penolakan retur.')
    st.write('Gunakan informasi yang sudah diketahui ketika pesanan dibuat. Data alasan retur dan penilaian setelah pengiriman tidak digunakan.')
