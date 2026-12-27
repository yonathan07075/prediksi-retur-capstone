"""Latih ulang konfigurasi terpilih tanpa menimpa model produksi."""
from pathlib import Path
import argparse
import joblib
import pandas as pd
from imblearn.pipeline import Pipeline
from imblearn.over_sampling import RandomOverSampler
from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder, FunctionTransformer
from preprocessing import ANGKA, KATEGORI, FITUR, bersihkan, BatasiEkstrem

ROOT = Path(__file__).resolve().parents[1]

def buat_pipeline(pengklasifikasi):
    angka_bersih = make_pipeline(SimpleImputer(strategy='median'), StandardScaler())
    kategori_bersih = make_pipeline(
        SimpleImputer(strategy='most_frequent'),
        OneHotEncoder(handle_unknown='ignore', sparse_output=False)
    )
    fitur_bersih = ColumnTransformer([
        ('numerik', angka_bersih, ANGKA),
        ('kategori', kategori_bersih, KATEGORI)
    ])
    return Pipeline([
        ('bersih', FunctionTransformer(bersihkan, validate=False)),
        ('batas', BatasiEkstrem()),
        ('fitur', fitur_bersih),
        ('seimbang', RandomOverSampler(random_state=42)),
        ('model', clone(pengklasifikasi))
    ])

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv', type=Path, default=ROOT/'data'/'BK_DS_Ecommerce_Return.csv')
    args = parser.parse_args()
    if not args.csv.is_file():
        parser.error('CSV tidak ditemukan. Lihat data/SUMBER.md atau gunakan --csv.')
    df = pd.read_csv(args.csv)
    target = 'return_requested'
    unik = df.drop_duplicates(subset=df.columns.drop(['order_id', target]))
    x, uji, y, aktual = train_test_split(unik[FITUR], unik[target], test_size=0.2,
                                        stratify=unik[target], random_state=42)
    pipeline = buat_pipeline(RandomForestClassifier(n_estimators=80, max_depth=22,
                                                    min_samples_leaf=50, random_state=42))
    pipeline.fit(x, y)
    pred = pipeline.predict(uji)
    print('F1:', f1_score(aktual, pred))
    print(confusion_matrix(aktual, pred))
    lokasi = ROOT / 'outputs' / 'model_retur.joblib'
    lokasi.parent.mkdir(exist_ok=True)
    joblib.dump(pipeline, lokasi, compress=3)
    print('Tersimpan di', lokasi)

if __name__ == '__main__':
    main()
