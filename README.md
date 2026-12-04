# Senaryo 8: Acil Durum Nakliye Dronu — ACO ile Rota Optimizasyonu

- **Öğrenci:** Enes Ünal (2312721018)
- **Senaryo:** Isparta merkezde belirlenen afet ve acil durum toplanma alanlarına paket taşıyan acil durum nakliye dronu için en kısa kapalı rotanın belirlenmesi.
- **Yöntem:** Karınca Kolonisi Optimizasyonu (Ant Colony Optimization - ACO) & Google Maps API (Geocoding ve mesafe matrisi, Haversine yedek desteği ile).

## Proje Yapısı

```text
aco_yol_optimizasyonu/
├── main.py
├── config.py
├── requirements.txt
├── .gitignore
├── .env.example
├── data/
│   └── coordinates.py
├── core/
│   ├── haversine.py
│   ├── matrix_utils.py
│   └── ant_algorithm.py
├── visual/
│   └── plotting.py
├── odev_sunum.ipynb
└── README.md
```

## Kurulum

1. Depoyu klonlayın ve klasöre girin:
   ```bash
   git clone [https://github.com/EnesUnal0/aco_yol_optimizasyonu.git](https://github.com/EnesUnal0/aco_yol_optimizasyonu.git)
   cd aco_yol_optimizasyonu
   ```
2. Sanal ortam oluşturun ve bağımlılıkları yükleyin:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. `.env.example` dosyasını örnek alarak proje kök dizininde `.env` dosyası oluşturun ve API anahtarınızı ekleyin:
   ```env
   GOOGLE_MAPS_API_KEY=api_anahtariniz
   ```
   *(Not: `.env`, `.streamlit/secrets.toml` ve `figure/` klasörü `.gitignore` ile korunmaktadır.)*

## Kullanım

- **Streamlit Arayüzünü Başlatma:**
  ```bash
  streamlit run main.py
  ```
  Sol panelden karınca sayısı, iterasyon sayısı, $\alpha$, $\beta$ ve buharlaşma oranı ($\rho$) ayarlanabilir; harita üzerinde en kısa rota ve iterasyonlara göre mesafe değişimi görüntülenebilir.
- **Jupyter Notebook:**
  `odev_sunum.ipynb` dosyasındaki hücreler sırayla çalıştırılarak akış ve sonuçlar incelenebilir.