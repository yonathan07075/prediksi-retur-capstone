"""Transformasi masukan yang sama untuk pelatihan dan prediksi."""
import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin

ANGKA = ['product_weight_kg', 'account_age_months', 'promised_delivery_days',
         'order_amount_hike_pct', 'locker_distance_km', 'estimated_monthly_spend_usd']
KATEGORI = ['customer_city', 'customer_segment', 'order_priority', 'package_size',
            'product_category', 'payment_method', 'shipping_method', 'preferred_contact_channel']
FITUR = ANGKA + KATEGORI

def bersihkan(X):
    """Aturan tetap per pesanan. Tidak menghitung statistik dari baris lain."""
    z = X.loc[:, FITUR].copy()
    for k in FITUR:
        s = z[k].astype('string').str.strip().str.casefold().str.replace(r'\s+', ' ', regex=True)
        s = s.mask(s.isin(['', '?', '-', 'tidak diisi']))
        if k == 'account_age_months':
            s = s.str.replace(r'\s*months?$', '', regex=True).replace({'<1': '0', '>20': '21'})
        if k in ANGKA:
            z[k] = pd.to_numeric(s, errors='coerce').astype(float).replace([np.inf, -np.inf], np.nan)
        else:
            z[k] = s.astype(object).where(s.notna(), np.nan)
    for k in ['account_age_months','promised_delivery_days','locker_distance_km','estimated_monthly_spend_usd']:
        z.loc[z[k] < 0, k] = np.nan
    z.loc[z.product_weight_kg <= 0, 'product_weight_kg'] = np.nan
    z['account_age_months'] = z.account_age_months.clip(upper=21)
    z.loc[z.order_amount_hike_pct < -100, 'order_amount_hike_pct'] = np.nan
    return z

class BatasiEkstrem(TransformerMixin, BaseEstimator):
    """Batasi ekor kanan berat dan jarak menurut persentil data latih."""
    def fit(self, X, y=None):
        self.batas_ = X[['product_weight_kg','locker_distance_km']].quantile(0.995)
        return self

    def transform(self, X):
        z = X.copy()
        for k, batas in self.batas_.items():
            z[k] = z[k].clip(upper=batas)
        return z
