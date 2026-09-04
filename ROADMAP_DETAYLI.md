# Hızlandırılmış AI Engineering Yol Haritası

**Başlangıç:** 3 Eylül 2026  
**İlk hedef tarihi:** 31 Aralık 2026  
**Hedef tempo:** Haftada 10–12 saat  
**Başlangıç kabulü:** Python sözdizimi ve temel programlama biliniyor; notebook'lar eksik
noktaları bulmak için hızlı kontrol amacıyla kullanılacak.

Bu planın amacı bütün başlıkları yalnızca görmek değil; veri alan, işleyen, model eğiten,
sonucunu değerlendiren ve kullanıcıya sunan bir AI uygulamasını baştan sona kurabilmek.

## Yılbaşındaki hedef

Hedef tempoda çalışıldığında 31 Aralık 2026'da:

- Python tarafındaki eksikler kapatılmış,
- NumPy, pandas ve SQL ile veri hazırlanabiliyor,
- scikit-learn ile doğru deney düzeni kurulabiliyor,
- PyTorch ile temel bir model eğitilebiliyor,
- embedding, retrieval ve RAG akışı anlaşılmış,
- küçük ama çalışan bir AI uygulaması testleri ve README'siyle sunulmuş

olmalı.

Bu hedef uzmanlık anlamına gelmez. Yılbaşındaki seviye, makine öğrenmesi ve LLM
uygulamalarında bağımsız proje geliştirebilecek sağlam bir başlangıç seviyesidir.

## Temel çalışma ilkeleri

1. **Bildiklerini tekrar tekrar izleme.** Bir konuyu bakmadan uygulayabiliyorsan hızlı geç.
2. **Bilmediğini testle bul.** Önce küçük görev çöz, yalnızca takıldığın kısmın anlatımına dön.
3. **Her aşamada ürün çıkar.** Notebook tek başına tamamlanmış çalışma sayılmaz.
4. **Tek ana proje üzerinde ilerle.** Her teknoloji için yarım kalan yeni proje açma.
5. **Kodu açıklayabil.** Çalışan fakat neden çalıştığı açıklanamayan kod öğrenilmiş sayılmaz.
6. **Önce basit çalışan sürüm.** Optimizasyon, arayüz ve gelişmiş mimari daha sonra gelir.
7. **Ölçmeden model seçme.** Baseline ve uygun metrik kurulmadan karmaşık modele geçme.

Bir konu için karar kuralı:

> Bakmadan küçük görev çözülüyor mu?  
> Evet → Kontrol testini yap ve ilerle.  
> Hayır → Çalışma kağıdı → rehberli alıştırma → bakmadan tekrar.

## 3 Eylül–31 Aralık 2026 haftalık plan

### Hazırlık — 3–6 Eylül

Amaç Python'a yeniden başlamak değil, eksik haritası çıkarmak.

- Bir metin veya JSON dosyasını okuyup veriyi dönüştür.
- En az üç küçük fonksiyon yaz.
- Bir dataclass ile veri modelle.
- Bir generator yaz ve yield mantığını açıkla.
- İki adet pytest testi yaz.
- Ruff ve mypy çıktısını okuyup düzelt.

Kullanılabilecek mevcut konular:

- 10_baslangic_mini_projesi
- 15_dosyalar_ve_json
- 17_oop_ve_dataclass
- 18_iterator_ve_generator
- 19_typing_test_logging
- 20_python_bitirme_projesi

Bu maddelerin çoğu rahatsa 00–14 arasındaki notebook'ları sırayla bitirmek gerekmez.
Yalnızca eksik çıkan derslere dönülür.

**Çıktı:** JSON girdisi alan, doğrulayan ve özet yazdıran küçük bir komut satırı programı.

---

### Hafta 1 — 7–13 Eylül: NumPy

Konular:

- ndarray, shape, dtype ve ndim
- İndeksleme, slicing ve boolean mask
- Vektörleştirme
- Broadcasting
- Axis kavramı
- Ortalama, standart sapma, min ve max
- Rastgele sayı üretimi ve seed

Uygulama:

- Döngüyle yapılan bir hesabı NumPy ile yeniden yaz.
- Satır ve sütun bazında özet çıkar.
- Hatalı shape ve broadcasting örneklerini bilinçli olarak üret ve düzelt.

**Geçiş ölçütü:** 1000 satır ve 20 sütunlu bir veri üzerinde satır ve sütun işlemlerinin hangi
axis ile yapıldığını açıklayabilmek.

### Hafta 2 — 14–20 Eylül: pandas temelleri

Konular:

- Series ve DataFrame
- CSV ve JSON okuma
- head, info ve describe
- Sütun seçme, loc ve iloc
- Filtreleme ve sıralama
- Eksik değerler
- Veri tipi dönüşümleri
- Tarih sütunları ve metin temizleme

Uygulama:

- Kirli bir tabloyu temizle.
- Eksik, tekrar eden ve yanlış tipteki kayıtları raporla.
- Temiz sonucu data/processed klasörüne kaydet.

**Geçiş ölçütü:** Ham veriyi değiştirmeden tekrarlanabilir bir temizleme fonksiyonu yazabilmek.

### Hafta 3 — 21–27 Eylül: pandas analizi ve görselleştirme

Konular:

- groupby ve agg
- merge, join ve concat
- Pivot table
- Kategorik ve zaman tabanlı özetler
- Matplotlib ve Seaborn temelleri
- Grafik türünü soruya göre seçme
- Yanıltıcı eksen ve ölçeklerden kaçınma

Uygulama:

- En az üç iş sorusu belirle.
- Her soruyu tablo ve uygun grafikle cevapla.
- Bulguları kısa Markdown metinleriyle açıkla.

**Çıktı:** Temizleme, analiz ve grafik içeren bir keşifsel veri analizi notebook'u.

### Hafta 4 — 28 Eylül–4 Ekim: SQL

Konular:

- SELECT, WHERE, ORDER BY ve LIMIT
- GROUP BY ve HAVING
- INNER JOIN ve LEFT JOIN
- Alt sorgular ve CTE
- Window functions
- CASE WHEN
- NULL davranışı
- Temel indeks sezgisi

Uygulama:

- Aynı analizi önce pandas, sonra SQL ile yap.
- En az iki tabloyu birleştir.
- Grup içi sıralama için bir window function kullan.

**Geçiş ölçütü:** JOIN sonucunda satır sayısının neden arttığını veya azaldığını açıklayabilmek.

### Hafta 5 — 5–11 Ekim: ML için gerekli matematik ve istatistik

Konular:

- Vektör, matris, dot product ve norm
- Ortalama, medyan, varyans ve standart sapma
- Dağılım ve örnekleme
- Korelasyon ile nedensellik farkı
- Koşullu olasılık
- Türev, gradient ve gradient descent sezgisi
- Loss fonksiyonunun görevi

Uygulama:

- Lineer regresyon tahminini vektör işlemleriyle hesapla.
- Ortalama karesel hatayı elle ve NumPy ile doğrula.
- Küçük bir gradient descent deneyi yap.

Matematikte amaç formül ezberlemek değil, model eğitiminde karşılaşılan işlemleri okuyabilmek.

---

### Hafta 6 — 12–18 Ekim: Makine öğrenmesi deney düzeni

Konular:

- Problemi regression veya classification olarak çerçeveleme
- Baseline
- Train, validation ve test ayrımı
- Cross-validation
- Data leakage
- Preprocessing
- scikit-learn Pipeline

Uygulama:

- Önce basit bir baseline kur.
- Sayısal ve kategorik sütunlara ayrı dönüşüm uygula.
- Bütün dönüşümleri pipeline içine al.

**Geçiş ölçütü:** Test verisinin eğitim sırasında neden kullanılmaması gerektiğini örnekle
açıklayabilmek.

### Hafta 7 — 19–25 Ekim: Regression ve classification

Konular:

- Linear ve logistic regression
- MAE, MSE ve RMSE
- Accuracy, precision, recall ve F1
- Confusion matrix
- ROC-AUC ve PR-AUC
- Threshold seçimi
- Class imbalance

Uygulama:

- Aynı problem üzerinde en az iki model karşılaştır.
- Metrik seçimini gerçek problem maliyetiyle gerekçelendir.
- Classification threshold'unu değiştirip sonucu incele.

### Hafta 8 — 26 Ekim–1 Kasım: Ağaç modelleri ve model iyileştirme

Konular:

- Decision tree
- Random forest
- Gradient boosting
- Overfitting ve regularization
- Feature importance
- Hyperparameter search
- Hata analizi

Uygulama:

- Baseline, lineer model ve ağaç modelini aynı bölünmede karşılaştır.
- En kötü tahminleri ayrı incele.
- Tuning öncesi ve sonrası sonucu kaydet.

### Hafta 9 — 2–8 Kasım: Uçtan uca ML projesi

Proje akışı:

1. Problemi ve başarı metriğini yaz.
2. Veriyi doğrula ve temizle.
3. Baseline oluştur.
4. Pipeline kur.
5. Birden fazla modeli karşılaştır.
6. Hata analizi yap.
7. En iyi modeli kaydet.
8. Tahmin yapan küçük bir CLI veya API oluştur.
9. Test ve README ekle.

**Aşama çıktısı:** Veri sızıntısı olmayan, tekrarlanabilir ve açıklanmış bir tabular ML projesi.

---

### Hafta 10 — 9–15 Kasım: PyTorch temelleri

Konular:

- Tensor ve shape
- Broadcasting
- CPU ve GPU cihaz yönetimi
- Autograd
- Parametre, gradient ve optimizer
- nn.Module
- Forward pass ve loss

Uygulama:

- Basit tensor işlemleri yap.
- Küçük bir lineer modeli elle ve PyTorch ile karşılaştır.
- Gradient değerlerini incele.

### Hafta 11 — 16–22 Kasım: Eğitim döngüsü

Konular:

- Dataset ve DataLoader
- Batch
- Train ve eval modu
- Eğitim ve doğrulama döngüsü
- Checkpoint
- Early stopping
- Learning rate
- Tekrarlanabilirlik ve seed

Uygulama:

- Eğitim fonksiyonunu notebook dışına taşı.
- Her epoch için loss ve metrik kaydet.
- En iyi modeli kaydedip yeniden yükle.

### Hafta 12 — 23–29 Kasım: Sinir ağları ve embeddings

Konular:

- MLP
- Aktivasyon fonksiyonları
- Normalization ve dropout
- Embedding katmanı
- Sequence verisi
- Padding ve mask

Uygulama:

- Küçük bir classification modeli eğit.
- Eğitim ve doğrulama eğrilerini çiz.
- Overfitting belirtilerini yorumla.

### Hafta 13 — 30 Kasım–6 Aralık: Attention ve transformer

Konular:

- Query, key ve value sezgisi
- Scaled dot-product attention
- Self-attention
- Positional information
- Transformer block
- Tokenization
- Pretrained model kullanma

Uygulama:

- Küçük sayılarla attention hesabını takip et.
- Hazır bir tokenizer'ın çıktısını incele.
- Küçük bir pretrained modeli inference amacıyla kullan.

**Aşama çıktısı:** Eğitim ve değerlendirme kodu ayrılmış, checkpoint üreten bir PyTorch projesi.

---

### Hafta 14 — 7–13 Aralık: LLM uygulama temelleri

Konular:

- Prompt, system instruction ve context
- Token ve context window
- Temperature ve determinism
- Structured output
- Tool calling
- Retry, timeout ve hata yönetimi
- Maliyet ve gecikme ölçümü

Uygulama:

- Serbest metin yerine doğrulanan yapılandırılmış çıktı al.
- Hatalı model cevabını yakala.
- Her istek için süre ve yaklaşık maliyet kaydet.

### Hafta 15 — 14–20 Aralık: Embeddings ve RAG

Konular:

- Embedding
- Chunking
- Metadata
- Benzerlik araması
- Vector store
- Retrieval
- Reranking
- Kaynaklı cevap üretme

Uygulama:

- Küçük bir belge koleksiyonunu parçala.
- Soruyla ilgili parçaları getir.
- Modelin yalnızca getirilen bağlamdan cevap vermesini iste.
- Cevabın yanında kaynak göster.

### Hafta 16 — 21–27 Aralık: RAG değerlendirme ve güvenilirlik

Konular:

- Retrieval ve generation kalitesini ayrı ölçme
- Test soru seti
- Recall@k benzeri retrieval ölçümleri
- Cevap doğruluğu ve kaynak bağlılığı
- Hallucination
- Prompt injection temel savunmaları
- Cache ve maliyet optimizasyonu

Uygulama:

- En az 20 soruluk küçük bir değerlendirme seti hazırla.
- Yanlış cevapları retrieval, model ve prompt şeklinde sınıflandır.
- Bir iyileştirme yapıp önce ve sonra sonucunu karşılaştır.

### Teslim haftası — 28–31 Aralık

Yıl sonu projesini kullanılabilir hale getir:

- Kod notebook dışındaki modüllere ayrılmış olmalı.
- Ayarlar environment variable üzerinden alınmalı.
- En az unit ve integration testleri bulunmalı.
- Tek komutla çalıştırılabilmeli.
- README kurulum, kullanım, mimari ve sınırlamaları anlatmalı.
- Örnek veri ve örnek çıktı bulunmalı.
- Kısa bir demo hazırlanmalı.

**Hedef ürün:** Belgeler üzerinde arama yapan, kaynaklı cevap üreten, küçük değerlendirme
seti bulunan bir RAG uygulaması.

## Tempoya göre yılbaşı sonucu

| Haftalık süre | Beklenen sonuç |
|---:|---|
| 5–6 saat | Veri ve SQL tamamlanır, klasik ML projesi büyük ölçüde çıkar |
| 8–10 saat | ML tamamlanır, PyTorch ilerler, LLM temellerine giriş yapılır |
| 10–12 saat | Basit ama ölçülmüş bir RAG projesi çıkar |
| 14–16 saat | RAG projesine API, Docker ve daha güçlü testler eklenebilir |

Takvim geriye düşerse konular rastgele sıkıştırılmaz. Öncelik sırası:

1. Doğru veri ve deney düzeni
2. Klasik ML
3. PyTorch temelleri
4. RAG
5. Arayüz ve deployment

## Haftalık çalışma düzeni

Örnek 10–12 saatlik program:

| Gün | Süre | Çalışma |
|---|---:|---|
| Pazartesi | 90 dk | Yeni kavram ve küçük kod deneyleri |
| Salı | 90 dk | Kontrollü alıştırmalar |
| Çarşamba | 120 dk | Ana proje |
| Perşembe | 90 dk | İkinci konu ve hata analizi |
| Cuma | 120 dk | Ana proje |
| Cumartesi | 180 dk | Entegrasyon, test ve raporlama |
| Pazar | 30–60 dk | Bakmadan tekrar ve gelecek hafta planı |

Bir çalışma oturumu:

1. 10 dakika bakmadan hatırlama
2. 20–30 dakika kavram
3. 40–60 dakika kod yazma
4. 10–20 dakika test, hata notu ve özet

## Proje merdiveni

### Proje 0 — Python kontrol projesi

JSON veya CSV okuyan, doğrulayan ve raporlayan CLI.

Kanıtlaması gerekenler:

- Fonksiyon tasarımı
- Dosya işlemleri
- Hata yönetimi
- Type hints
- Test
- Logging

### Proje 1 — Veri analiz hattı

Ham veriyi temizleyen, özetleyen ve grafik üreten tekrarlanabilir çalışma.

Kanıtlaması gerekenler:

- NumPy ve pandas
- SQL
- Veri kalitesi kontrolleri
- Anlaşılır görselleştirme

### Proje 2 — Klasik ML sistemi

Tabular veri üzerinde tahmin yapan ve model karşılaştıran çalışma.

Kanıtlaması gerekenler:

- Baseline
- Pipeline
- Cross-validation
- Doğru metrik
- Leakage önleme
- Hata analizi

### Proje 3 — PyTorch modeli

Dataset, eğitim döngüsü, değerlendirme ve checkpoint içeren model.

Kanıtlaması gerekenler:

- Tensor ve shape hakimiyeti
- Autograd
- Eğitim ve validation ayrımı
- Tekrarlanabilir deney

### Proje 4 — Değerlendirilen RAG uygulaması

Belge alıp indeksleyen, kaynaklı cevap veren ve test setiyle ölçülen sistem.

Kanıtlaması gerekenler:

- Chunking ve retrieval
- Structured output
- Kaynak bağlılığı
- Eval
- Maliyet ve gecikme takibi

### Proje 5 — Production AI ürünü

API, veri tabanı, kullanıcı arayüzü, gözlemlenebilirlik ve deployment içeren ürün.

Bu proje 2027'nin ilk ana hedefidir.

## Her aşamanın tamamlanma ölçütü

Bir aşama ancak şu şartlar sağlandığında tamamlanır:

- Temel kavramları kısa biçimde açıklayabiliyorsun.
- Referansa sürekli bakmadan küçük bir uygulama yazabiliyorsun.
- Normal, sınır ve hatalı girdileri test ediyorsun.
- Projeyi temiz ortamda yeniden çalıştırabiliyorsun.
- README başka birinin projeyi kurmasına yetiyor.
- Ne işe yaramadığını ve sınırlamalarını söyleyebiliyorsun.

## 2027 devam planı

### Ocak–Mart: Production AI

- FastAPI ve Pydantic
- REST, HTTP ve authentication
- PostgreSQL ve veri modelleme
- Redis, cache ve rate limiting
- Background jobs ve queue
- Docker ve Compose
- Unit, integration ve end-to-end test
- CI/CD
- Logging, metrics ve tracing
- Secret yönetimi ve güvenlik

**Çıktı:** Docker ile çalışan, API ve basit arayüzü bulunan, izlenebilir AI uygulaması.

### Nisan–Haziran: İleri LLM engineering

- Gelişmiş retrieval ve hybrid search
- Reranking
- Agent ve workflow tasarımı
- State ve memory
- Offline ve online eval
- Guardrail ve güvenlik
- Fine-tuning ve LoRA
- Quantization
- Model, prompt ve veri sürümleme
- Maliyet ve gecikme optimizasyonu

**Çıktı:** Ölçümlü ve karşılaştırmalı ikinci nesil LLM sistemi.

### Temmuz–Eylül: Uzmanlık seçimi

Bir ana alan seç:

- LLM application ve agent engineering
- ML engineering ve MLOps
- NLP
- Computer vision
- Data engineering

Seçilen alanda iki derin proje, bir teknik yazı, bir açık kaynak katkısı ve tasarım kararlarını
açıklayan mimari doküman hazırla.

### Ekim–Aralık: Portföy ve gerçek kullanım

- En güçlü iki projeyi temizle.
- Demo ve teknik dokümantasyon hazırla.
- Gerçek kullanıcı geri bildirimi topla.
- Performans, güvenlik ve maliyet sorunlarını ölç.
- Sistem tasarımı ve teknik görüşme pratiği yap.
- Küçük açık kaynak katkılarını sürdür.

## Kaçınılacak tuzaklar

- Sürekli eğitim videosu izleyip proje üretmemek
- Beş farklı projeyi aynı anda açmak
- Baseline kurmadan karmaşık modele geçmek
- Test verisine bakarak modeli iyileştirmek
- Matematiği tamamen bitirmeyi bekleyip model kurmamak
- Hazır kodu açıklamadan kopyalamak
- RAG sistemini yalnızca cevap verdi diye başarılı saymak
- Arayüzü model ve veri kalitesinden önce geliştirmek
- Hata, maliyet ve gecikme ölçmemek

## Aylık kontrol soruları

Her ayın sonunda şunları yazılı cevapla:

1. Bu ay hangi çalışan ürünü çıkardım?
2. Hangi problemi artık bakmadan çözebiliyorum?
3. En sık aldığım üç hata neydi?
4. Hangi metriği neden kullandım?
5. Projemin en zayıf noktası nedir?
6. Gelecek ay hangi tek ana çıktıyı üreteceğim?

Planın ana ölçüsü bitirilen video veya notebook sayısı değil; çalışan, test edilmiş ve
açıklanabilir proje sayısıdır.
