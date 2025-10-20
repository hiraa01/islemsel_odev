# TSP Genetik Algoritma Uygulaması

Bu proje, **Turnuva Seçimi** algoritması kullanarak **Traveling Salesman Problem (TSP)** çözen bir genetik algoritma uygulamasıdır.

##  Proje Özeti

Genetik algoritmalar, doğal seleksiyon ve genetik mekanizmaları taklit ederek karmaşık optimizasyon problemlerini çözer. Bu uygulama, TSP problemini çözmek için turnuva seçimi algoritmasını kullanır.

## 🧬 Genetik Algoritma Bileşenleri

### 1. **Turnuva Seçimi (Tournament Selection)**
- Rastgele seçilen birey gruplarından en iyi olanı seçer
- Çeşitliliği korur ve elitizmi önler
- Parametre: `tournament_size = 3`

### 2. **Çaprazlama (Crossover)**
- **Order Crossover (OX)**: TSP için özel olarak tasarlanmış
- İki ebeveynin genetik materyalini birleştirir
- Geçerli rotalar üretir

### 3. **Mutasyon (Mutation)**
- **Swap Mutation**: İki şehir pozisyonunu değiştirir
- **Inversion Mutation**: Rastgele bir bölümü ters çevirir
- Çeşitliliği artırır ve yerel minimumlardan kaçınır

### 4. **Elitizm**
- En iyi bireyleri korur
- Çözüm kalitesini garanti eder

##  Kurulum ve Çalıştırma

### Docker ile Çalıştırma (Önerilen)

```bash
# Docker image'ı oluştur
docker-compose build

# Uygulamayı çalıştır
docker-compose up

# Veya tek seferlik çalıştırma
docker-compose run --rm tsp-genetic
```

### Manuel Kurulum

```bash
# Gerekli paketleri yükle
pip install -r requirements.txt

# Uygulamayı çalıştır
python tsp_genetic.py
```

##  Algoritma Parametreleri

| Parametre | Varsayılan Değer | Açıklama |
|-----------|------------------|----------|
| `population_size` | 100 | Popülasyon boyutu |
| `tournament_size` | 3 | Turnuva boyutu |
| `crossover_rate` | 0.8 | Çaprazlama oranı |
| `mutation_rate` | 0.1 | Mutasyon oranı |
| `max_generations` | 500 | Maksimum nesil sayısı |
| `elitism_count` | 2 | Korunacak elit birey sayısı |

##  Özellikler

-  **Turnuva Seçimi** algoritması
-  **Order Crossover** çaprazlama
-  **Swap ve Inversion** mutasyon
-  **Elitizm** koruması
-  **Görselleştirme** (matplotlib)
-  **Detaylı istatistikler**
-  **Docker desteği**

## 📈 Çıktılar

Uygulama şu çıktıları üretir:

1. **Konsol Çıktısı**: Algoritma ilerlemesi ve sonuçlar
2. **Grafik**: En iyi rota ve uygunluk evrimi (`tsp_results.png`)
3. **İstatistikler**: Mesafe, uygunluk ve rota detayları

##  Özelleştirme

### Şehir Sayısını Değiştirme
```python
# tsp_genetic.py dosyasında
cities = create_random_cities(20, width=100, height=100)  # 20 şehir
```

### Parametreleri Ayarlama
```python
ga = GeneticAlgorithmTSP(
    cities=cities,
    population_size=200,      # Daha büyük popülasyon
    tournament_size=5,        # Daha büyük turnuva
    crossover_rate=0.9,       # Daha yüksek çaprazlama
    mutation_rate=0.05,       # Daha düşük mutasyon
    max_generations=1000,     # Daha fazla nesil
    elitism_count=5           # Daha fazla elitizm
)
```

##  Teorik Bilgi

### Turnuva Seçiminin Avantajları:
- **Çeşitlilik**: Zayıf bireylerin de seçilme şansı var
- **Basitlik**: Uygulaması kolay
- **Esneklik**: Turnuva boyutu ayarlanabilir
- **Performans**: Hızlı çalışır

##  Sonuçlar

Algoritma şu sonuçları verir:
- En kısa rota mesafesi
- Optimal şehir sırası
- Uygunluk evrimi grafiği
- Algoritma performans istatistikleri


Uygulamayı çalıştırdıktan sonra aldığınız çıktı şu şekilde görünecektir:

```bash
============================================================
📋 DETAYLI SONUÇLAR
============================================================
🏆 En İyi Mesafe: 350.55
🎯 En İyi Uygunluk: 0.002853

🗺️  En İyi Rota:
   Şehir 0 → Şehir 4 → Şehir 7 → Şehir 8 → Şehir 12 → Şehir 2 → Şehir 14 → Şehir 5 → Şehir 11 → Şehir 9 → Şehir 3 → Şehir 1 → Şehir 6 → Şehir 13 → Şehir 10 → Şehir 0 (başa dönüş)

📍 Şehir Koordinatları:
   Şehir 0: (47.4, 78.3)
   Şehir 1: (13.0, 23.2)
   Şehir 2: (47.1, 54.7)
   Şehir 3: (29.8, 24.7)
   Şehir 4: (57.8, 92.7)
   Şehir 5: (48.1, 36.8)
   Şehir 6: (9.0, 16.0)
   Şehir 7: (86.1, 80.9)
   Şehir 8: (85.1, 25.0)
   Şehir 9: (35.2, 10.5)
   Şehir 10: (12.5, 61.4)
   Şehir 11: (45.0, 24.8)
   Şehir 12: (74.7, 32.3)
   Şehir 13: (0.6, 12.7)
   Şehir 14: (42.4, 59.5)

📊 Algoritma İstatistikleri:
   - Toplam şehir sayısı: 15
   - Olası rota sayısı: 87178291200

💾 Sonuçlar 'tsp_results.png' dosyasına kaydedildi.
```

### 🎯 Çıktı Açıklaması:

- **En İyi Mesafe**: Bulunan en kısa rota uzunluğu
- **En İyi Uygunluk**: Genetik algoritmanın uygunluk değeri (1/mesafe)
- **En İyi Rota**: Optimal şehir ziyaret sırası
- **Şehir Koordinatları**: Her şehrin (x,y) konumu
- **Algoritma İstatistikleri**: Problem karmaşıklığı bilgileri