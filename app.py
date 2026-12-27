"""Aplikasi Streamlit untuk klasifikasi pengajuan retur saat pemesanan."""
from pathlib import Path
import sys
import joblib
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
# Pipeline tersimpan merujuk ke modul bernama preprocessing.
sys.path.insert(0, str(ROOT / 'src'))
from ui import navigasi, buka, judul, bagian, kartu, teks, usia_label
from preprocessing import FITUR, KATEGORI

st.set_page_config(page_title='Prediksi retur pesanan', page_icon=':material/local_shipping:', layout='wide')

@st.cache_resource
def muat():
    return joblib.load(ROOT / 'model' / 'model_retur.joblib')

pipe = muat()
pengklasifikasi = pipe.named_steps['model']
nama_model = {'DecisionTreeClassifier':'Decision Tree', 'RandomForestClassifier':'Random Forest',
              'VotingClassifier':'Voting Classifier'}[type(pengklasifikasi).__name__]
encoder = pipe.named_steps['fitur'].named_transformers_['kategori'].steps[-1][1]
pilihan = dict(zip(KATEGORI, encoder.categories_))




ss = st.session_state
ss.setdefault("menu", "Prediksi")
ss.setdefault("riwayat", [])
ss.setdefault("isian", {})
navigasi(nama_model)

def transaksi_baru(angka=16.3):
    return dict(customer_city="singapore", customer_segment="consumer", account_age_months=8,
                preferred_contact_channel="email", estimated_monthly_spend_usd=315.0, payment_method="credit card",
                product_category="electronics", package_size="medium", product_weight_kg=1.0,
                order_amount_hike_pct=angka,order_priority="normal",shipping_method="standard",
                promised_delivery_days=5,locker_distance_km=3.3)

if not ss.isian:
    ss.isian = transaksi_baru()
ss.setdefault("versi",0)
def contoh(angka):
    ss.isian = transaksi_baru(angka)
    ss.versi += 1

def prediksi(tabel):
    x = pd.DataFrame(tabel).loc[:, FITUR]
    return pipe.predict(x), pipe.predict_proba(x)[:, 1]

def simpan(sumber, baris, kelas, skor):
    ss.riwayat.insert(0, {"No": len(ss.riwayat)+1, "Sumber": sumber,
        "Prediksi": "Retur" if kelas else "Tidak retur", "Skor":round(float(skor),5), **baris})
    st.toast("Prediksi tersimpan di Riwayat.",icon=":material/check_circle:")

# Simpan nilai terpisah dari kunci widget agar tetap tersedia saat berpindah halaman.
data = ss.isian.copy()
def bidang(key):
    return f"input_{ss.versi}_{key}"

def pilih(key, label):
    opsi = list(range(22)) if key=="account_age_months" else list(pilihan[key])
    format_label = usia_label if key=="account_age_months" else teks
    idx = opsi.index(data[key]) if data[key] in opsi else 0
    data[key] = st.selectbox(label, opsi, index=idx, key=bidang(key),format_func=format_label)

def angka(key,label,bawah,langkah,atas=None,bantuan=None):
    data[key] = st.number_input(label,min_value=bawah,max_value=atas,value=data[key],step=langkah,
                                key=bidang(key),help=bantuan)

if ss.menu=="Prediksi":
    with st.container(horizontal=True,vertical_alignment="center",horizontal_alignment="distribute"):
        judul("Prediksi pengajuan retur","Ubah data pesanan untuk memperbarui hasil prediksi.")
        with st.container(horizontal=True,width="content",gap="xsmall"):
            with st.popover("Data contoh",icon=":material/description:"):
                st.caption("Pilih kenaikan nilai pesanan. Semua isian lain kembali ke contoh awal.")
                for persen in (11,30):
                    st.button(f"Contoh {persen}%",on_click=contoh,args=(float(persen),),width="stretch")
            st.button("Reset",icon=":material/refresh:",on_click=contoh,args=(16.3,))
    with st.container(key="kerja"):
        kiri, kanan = st.columns([1.85,1], gap="medium")
        with kiri, st.container(key="formulir",gap="small"):
            bagian("pelanggan","Pelanggan")
            with st.container(key="pelanggan"):
                pilih("customer_city","Kota pelanggan")
                pilih("customer_segment","Segmen pelanggan")
                pilih("account_age_months","Usia akun")
                pilih("preferred_contact_channel","Kanal kontak")
                angka("estimated_monthly_spend_usd","Belanja bulanan (USD)",0.,10.,bantuan="Estimasi belanja pelanggan per bulan.")
                pilih("payment_method","Pembayaran")
            st.divider()
            bagian("produk","Produk dan nilai pesanan")
            a,b=st.columns(2)
            with a:
                pilih("product_category","Kategori produk")
                angka("product_weight_kg","Berat produk (kg)",0.01,0.1)
            with b:
                pilih("package_size","Ukuran paket")
                angka("order_amount_hike_pct","Kenaikan nilai (%)",11.,0.1,30.,"Kenaikan nilai pesanan dalam data pelatihan berkisar antara 11% dan 30%.")
            st.divider()
            bagian("kirim","Pengiriman")
            a,b=st.columns(2)
            with a:
                pilih("order_priority","Prioritas pesanan")
                angka("promised_delivery_days","Estimasi kirim (hari)",0,1,15)
            with b:
                pilih("shipping_method","Metode pengiriman")
                angka("locker_distance_km","Jarak loker (km)",0.,0.1,bantuan="Jarak menuju loker pengambilan paket.")
        ss.isian = data.copy()
        kelas, skor = prediksi([data])
        with kanan:
            with st.container(key="laporan"):
                kartu("Hasil prediksi",kelas[0],skor[0],data)
                st.button("Simpan ke riwayat",icon=":material/bookmark_add:",type="primary",width="stretch",
                          on_click=simpan,args=("Pesanan",data,kelas[0],skor[0]))
            st.button("Bandingkan skenario", icon=":material/compare_arrows:", width="stretch", on_click=buka,args=("Simulasi",))

elif ss.menu=="Simulasi":
    judul("Simulasi pesanan", "A memakai pesanan dari menu Prediksi. Ubah satu nilai untuk melihat hasil skenario B.")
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
            kartu(f"{'AB'[i]} · {fitur} {nama}",k[i],s[i])
    beda = s[1]-s[0]
    st.write(f"**Selisih skor B dan A**  {beda:+.3f}".replace(".",",") +
             (" · Kelas berubah" if k[0]!=k[1] else " · Kelas tetap"))
    st.button("Simpan skenario B",type="primary", on_click=simpan,args=("Simulasi B",alternatif,k[1],s[1]),disabled=awal==akhir)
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
    st.altair_chart((batas+grafik.mark_line(color="#397ab8",strokeWidth=3)+titik_ab).properties(height=250),width="stretch")
    st.caption("Arahkan kursor ke grafik untuk membaca skor. Perubahan skor menggambarkan respons model, bukan hubungan sebab akibat.")

elif ss.menu=="Riwayat":
    judul("Riwayat prediksi", "Data tersimpan selama sesi ini. Unduh sebelum memuat ulang atau menutup halaman.")
    if not ss.riwayat:
        st.info("Belum ada prediksi tersimpan.")
        st.button("Buka prediksi",type="primary",on_click=buka,args=("Prediksi",))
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

elif ss.menu=="Evaluasi model":
    judul("Evaluasi model", "Hasil pengujian Retur Capstone pada 3.832 profil dengan 958 pengajuan aktual.")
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
        skor_teks=f"{persen:.2f}%".replace(".",",")
        warna="#397ab8" if nama=="Random Forest" else "#899db3"
        st.markdown(f'<div class="pasangan"><span>{nama}</span><b>{skor_teks}</b></div><div style="height:9px;background:#899db327;margin-top:.4rem"><div style="height:100%;width:{persen}%;background:{warna}"></div></div>',unsafe_allow_html=True)
    st.caption({"Accuracy":"Proporsi seluruh prediksi yang benar.","Precision":"Dari prediksi retur, berapa yang benar-benar mengajukan retur?",
                "Recall":"Dari semua pengajuan aktual, berapa yang berhasil ditemukan?","F1-score":"Rata-rata harmonik precision dan recall untuk kelas retur."}[pilihan_m])
    st.write("Random Forest dipilih berdasarkan rata-rata F1 validasi silang tertinggi (50,38%). Data uji digunakan untuk evaluasi setelah pemilihan model.")
