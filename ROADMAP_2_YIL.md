# Mezuniyete Kadar 2 Yıllık AI/ML Engineering Roadmap

**Dönem:** Eylül 2026 – Ağustos 2028  
**Ana hedef:** Mezun olurken junior AI Engineer veya ML Engineer rollerine başvurabilecek;
Python backend ve data rollerine de açık kalabilecek bir profil oluşturmak.  
**Normal tempo:** Okul döneminde haftada 8–12 saat, yaz döneminde staj veya proje için daha
yoğun çalışma.

Mezuniyette amaç her AI konusunu bilmek değildir. Güçlü yazılım temeli, doğru ML deney düzeni,
bir uzmanlık yönü ve gerçek kullanıma yaklaşan üç güçlü proje yeterlidir.

## Mezuniyet profili

İki yılın sonunda şunları gösterebilmelisin:

- Python ile temiz, modüler ve test edilen uygulama geliştirmek
- SQL ile veri sorgulamak; pandas ve NumPy ile veri hazırlamak
- Bir ML problemini doğru metrik ve baseline ile kurmak
- scikit-learn ve PyTorch ile model eğitmek ve değerlendirmek
- LLM, embedding, RAG ve tool calling akışlarını kullanmak
- Model veya LLM uygulamasını API olarak sunmak
- PostgreSQL, Docker ve CI/CD ile uygulamayı çalıştırmak
- Deney, veri, model, maliyet ve hata kayıtlarını takip etmek
- Teknik kararları Türkçe ve İngilizce açıklamak
- Üç güçlü projeyi canlı demo ve anlaşılır README ile göstermek
- En az bir staj, araştırma, açık kaynak katkısı veya gerçek kullanıcı deneyimi edinmek

## Beş paralel gelişim hattı

Konular yalnızca sırayla değil, aşağıdaki beş hat birlikte geliştirilir.

### 1. Yazılım mühendisliği

- Python derinliği
- Git ve GitHub
- Linux ve terminal
- Paket ve sanal ortam yönetimi
- Test, typing ve logging
- HTTP, REST ve API tasarımı
- Veri tabanı
- Docker ve CI/CD
- Temel sistem tasarımı

### 2. Veri ve matematik

- NumPy ve pandas
- SQL
- Veri temizleme ve görselleştirme
- Olasılık ve istatistik
- Lineer cebir
- Türev, gradient ve optimizasyon sezgisi

### 3. ML, derin öğrenme ve LLM

- Klasik makine öğrenmesi
- PyTorch
- NLP veya computer vision temelleri
- Transformer
- LLM uygulamaları
- RAG, agent ve eval

### 4. Proje ve portföy

- Tekrarlanabilir deney
- Temiz repository
- Test ve CI
- Mimari açıklama
- Canlı demo
- Gerçek problem ve kullanıcı geri bildirimi

### 5. Kariyer

- Teknik İngilizce
- Staj
- CV ve LinkedIn
- Algoritma ve SQL mülakatları
- Teknik anlatım
- Açık kaynak ve topluluk

## Genel zaman çizelgesi

| Dönem | Ana odak | Ana çıktı |
|---|---|---|
| Eyl–Kas 2026 | Mühendislik kontrolü, veri, SQL | Veri analiz hattı |
| Ara 2026–Şub 2027 | Klasik ML | Uçtan uca ML API |
| Mar–May 2027 | PyTorch ve derin öğrenme | Eğitilmiş DL modeli |
| Haz–Ağu 2027 | LLM, RAG, staj | Kaynaklı RAG uygulaması |
| Eyl–Kas 2027 | Backend ve MLOps | Production sürümü |
| Ara 2027–Şub 2028 | İleri LLM veya uzmanlık | Derinleştirilmiş sistem |
| Mar–May 2028 | Bitirme projesi ve başvurular | Gerçek kullanıcıya açık capstone |
| Haz–Ağu 2028 | Mülakat ve mezuniyet geçişi | İşe hazır portföy |

---

## 1. Çeyrek — Eylül–Kasım 2026

### Amaç

Python bilgisini kısa bir kontrolle doğrulayıp veri ve SQL tarafını güçlü hale getirmek.

### Teknik konular

- Fonksiyonlar, sınıflar, dataclass ve generator
- Dosya, CSV ve JSON
- Exception handling
- Type hints, pytest, Ruff ve logging
- Modül, paket, sanal ortam ve dependency yönetimi
- NumPy array, shape, broadcasting, axis ve vektörleştirme
- pandas filtreleme, groupby, merge, tarih ve eksik veri
- Matplotlib veya Seaborn
- SQL SELECT, JOIN, GROUP BY, CTE ve window functions
- Git branch, commit, merge ve temel pull request akışı

### Matematik

- Vektör ve matris
- Ortalama, varyans ve standart sapma
- Dağılım ve örnekleme
- Korelasyon ve nedensellik farkı
- Dot product ve norm

### Proje 1 — Veri analiz hattı

Bir CSV veya açık veri setini:

1. doğrula,
2. temizle,
3. SQL veya pandas ile analiz et,
4. grafiklerle açıkla,
5. temiz çıktıyı kaydet.

Projede bulunması gerekenler:

- src klasöründe tekrar kullanılabilir kod
- tests klasöründe veri doğrulama testleri
- Ham ve işlenmiş verinin ayrılması
- Kurulum ve çalıştırma adımları
- En az üç analitik soru ve cevap

### Çeyrek sonu kontrolü

- Bilmediğin bir CSV dosyasını inceleyebiliyor musun?
- JOIN sonucundaki satır sayısını açıklayabiliyor musun?
- Notebook kodunu fonksiyonlara ve dosyalara ayırabiliyor musun?
- Testleri tek komutla çalıştırabiliyor musun?

Bu soruların çoğuna evet diyorsan klasik ML aşamasına geç.

---

## 2. Çeyrek — Aralık 2026–Şubat 2027

### Amaç

Model çalıştırmayı değil, doğru makine öğrenmesi deneyi kurmayı öğrenmek.

### Teknik konular

- Problem framing
- Regression ve classification
- Baseline
- Train, validation ve test ayrımı
- Cross-validation
- Data leakage
- Feature preprocessing
- scikit-learn Pipeline ve ColumnTransformer
- Linear ve logistic regression
- Decision tree ve random forest
- Gradient boosting
- MAE, RMSE, precision, recall, F1, ROC-AUC ve PR-AUC
- Class imbalance ve threshold seçimi
- Hyperparameter search
- Feature importance ve temel model açıklanabilirliği
- Model kaydetme ve yükleme
- FastAPI ile basit inference endpoint'i

### Matematik

- Loss fonksiyonu
- Gradient descent
- Bias ve variance
- Regularization
- Olasılık ve koşullu olasılık
- Güven aralığı ve temel hipotez testi

### Proje 2 — Uçtan uca klasik ML sistemi

Gerçek bir tabular problem seç:

- fiyat tahmini,
- müşteri kaybı,
- talep tahmini,
- sahtekârlık veya risk sınıflandırması.

Proje akışı:

1. Problemi ve başarı metriğini tanımla.
2. Baseline kur.
3. Veriyi pipeline içinde dönüştür.
4. En az üç modeli aynı koşulda karşılaştır.
5. Cross-validation uygula.
6. Hata analizi yap.
7. Modeli kaydet.
8. FastAPI endpoint'i oluştur.
9. Unit ve API testleri ekle.

### Kariyer adımı

- Bir sayfalık ilk CV sürümünü hazırla.
- GitHub profilindeki sabitlenmiş projeleri düzenle.
- Yaz stajları için Aralık–Mart arasında düzenli başvuru yap.
- Ayda en az iki kişiden CV veya proje geri bildirimi al.

### Çeyrek sonu kontrolü

- Neden accuracy yerine başka bir metrik seçtiğini açıklayabiliyor musun?
- Test verisini eğitim kararlarından uzak tutabiliyor musun?
- Model sonucunu API üzerinden döndürebiliyor musun?
- Bir başarısız tahmini inceleyebiliyor musun?

---

## 3. Çeyrek — Mart–Mayıs 2027

### Amaç

PyTorch ile eğitim döngüsünü anlayıp bir derin öğrenme modelini tekrarlanabilir şekilde eğitmek.

### Teknik konular

- Tensor, shape ve broadcasting
- CPU ve GPU cihaz yönetimi
- Autograd
- nn.Module
- Dataset ve DataLoader
- Forward pass, loss, backward ve optimizer
- Batch, epoch ve learning rate
- Train ve evaluation modu
- Checkpoint ve early stopping
- MLP
- CNN temelleri
- Embedding ve sequence verisi
- Normalization, dropout ve regularization
- Deney takibi
- Transfer learning

### Uzmanlık ön seçimi

Bu dönemin sonunda aşağıdakilerden birine daha fazla zaman ayır:

- NLP ve LLM
- Computer vision
- Tabular ML ve MLOps
- Veri mühendisliği

Ana rota AI engineering olduğu için önerilen varsayılan yön NLP ve LLM'dir. Diğer alanlara
merakın daha güçlüyse rota değiştirilebilir.

### Proje 3 — PyTorch projesi

Bir metin veya görüntü sınıflandırma problemi çöz.

Projede bulunması gerekenler:

- Eğitim ve değerlendirme kodunun ayrılması
- Config ile deney ayarları
- Seed ve tekrarlanabilirlik
- Eğitim ve validation grafikleri
- En iyi checkpoint'in kaydedilmesi
- Hata örneklerinin incelenmesi
- Basit inference komutu

### Çeyrek sonu kontrolü

- Bir batch'in shape'ini katmanlar boyunca takip edebiliyor musun?
- Gradient'in nerede ve neden oluştuğunu açıklayabiliyor musun?
- Overfitting'i grafik üzerinde görebiliyor musun?
- Kaydedilen modeli yeni veri üzerinde çalıştırabiliyor musun?

---

## 4. Çeyrek — Haziran–Ağustos 2027

### Amaç

İlk yılın bilgisini LLM ve RAG uygulamasında birleştirmek; mümkünse staj veya gerçek kullanıcı
deneyimi kazanmak.

### Teknik konular

- Tokenization
- Embedding
- Attention ve transformer sezgisi
- Pretrained model kullanımı
- Model API'leri ve structured output
- Prompt tasarımı
- Chunking ve metadata
- Vector search
- Retrieval ve reranking
- Kaynaklı cevap üretme
- RAG değerlendirme
- Hallucination ve prompt injection
- Tool calling
- Agent state ve temel workflow
- Token, maliyet ve latency takibi

### Proje 4 — Kaynaklı RAG uygulaması

Bir belge alanı seç:

- üniversite ders notları,
- mevzuat,
- teknik dokümantasyon,
- şirket içi bilgi tabanı,
- akademik makale koleksiyonu.

Projede bulunması gerekenler:

- Belge yükleme ve parçalama
- Metadata saklama
- Retrieval
- Cevapta kaynak gösterme
- En az 30 soruluk değerlendirme seti
- Retrieval ve cevap kalitesinin ayrı ölçülmesi
- Hata sınıflandırması
- Maliyet ve gecikme kaydı

### Staj planı

Staj bulunursa:

- Sadece verilen görevi bitirme; kullanılan sistemi ve kararları anlamaya çalış.
- Yaptığın işleri gizlilik kurallarını ihlal etmeden haftalık not et.
- Kod inceleme, issue ve ekip çalışma alışkanlıklarına odaklan.
- Dönem sonunda ölçülebilir katkını CV maddesine dönüştür.

Staj bulunmazsa:

- Açık kaynak issue çöz.
- Bir öğretim üyesinin araştırma projesine katıl.
- Küçük bir kurum veya öğrenci topluluğu için gerçek problem çöz.
- Projeni en az beş kullanıcıya denet.

### Birinci yıl kontrolü

İlk yılın sonunda:

- İki veya üç düzgün repository,
- En az bir çalışan API,
- Klasik ML ve PyTorch deneyimi,
- Değerlendirilen bir RAG prototipi,
- İlk staj veya gerçek kullanıcı deneyimi

hedeflenir.

---

## 5. Çeyrek — Eylül–Kasım 2027

### Amaç

Çalışan prototipi production'a yaklaşan bir sisteme dönüştürmek.

### Teknik konular

- FastAPI ve Pydantic
- Async I/O
- PostgreSQL
- Veri modeli ve migration
- Redis ve cache
- Background job ve queue
- Authentication ve authorization
- Rate limiting
- Environment variable ve secret yönetimi
- Docker ve Docker Compose
- GitHub Actions ile CI
- Unit, integration ve end-to-end test
- Logging, metrics ve tracing
- MLflow ile deney ve model takibi
- Temel cloud deployment

Kubernetes bu aşamada zorunlu değildir. Tek sunucu veya yönetilen platform üzerinde düzgün
çalışan Docker uygulaması önceliklidir.

### Proje 4.1 — RAG sisteminin production sürümü

Önceki RAG projesine:

- API,
- kullanıcı ve oturum verisi,
- veri tabanı,
- background indexing,
- cache,
- rate limit,
- gözlemlenebilirlik,
- CI/CD,
- Docker kurulumu

ekle.

### Çeyrek sonu kontrolü

- Uygulamayı temiz bilgisayarda çalıştırabiliyor musun?
- Başarısız bir isteği log ve trace üzerinden takip edebiliyor musun?
- Model veya prompt değişikliğinin etkisini ölçebiliyor musun?
- Secret bilgileri repository dışında tutabiliyor musun?

---

## 6. Çeyrek — Aralık 2027–Şubat 2028

### Amaç

Seçilen alanda derinleşmek ve sıradan tutorial projelerinden ayrılmak.

### Ortak konular

- Deney ve veri sürümleme
- Offline ve online eval
- A/B test sezgisi
- Model ve prompt karşılaştırma
- Performans profilleme
- Maliyet optimizasyonu
- Güvenlik ve kötüye kullanım senaryoları
- Teknik dokümantasyon

### NLP ve LLM yolu

- Hybrid retrieval
- Reranking
- Query transformation
- Gelişmiş RAG
- Agent workflow
- Memory sınırları
- Fine-tuning ve LoRA
- Quantization
- Açık kaynak model serving

### ML engineering yolu

- Feature pipeline
- Batch ve online inference
- Model registry
- Data ve concept drift
- Monitoring
- Retraining workflow
- Queue ve ölçekleme

### Computer vision yolu

- Transfer learning
- Detection veya segmentation
- Augmentation
- Model evaluation
- Inference optimizasyonu
- Edge veya servis deployment

### Kariyer adımı

- Haftada bir teknik yazı veya proje notu yayımla.
- Ayda en az bir açık kaynak issue veya katkı dene.
- Mezuniyet projesinin problemini ve kullanıcı grubunu seç.
- İş ilanlarını inceleyip eksik beceri matrisi çıkar.

---

## 7. Çeyrek — Mart–Mayıs 2028

### Amaç

Mezuniyet projesini gerçek kullanıcıya açmak ve iş başvurularına başlamak.

### Bitirme projesi ölçütleri

Proje:

- gerçek ve net bir problem çözmeli,
- kullanıcı veya veri sahibi bulunmalı,
- başarı metriği içermeli,
- yalnızca notebook olmamalı,
- API ve mümkünse küçük bir arayüz sunmalı,
- testleri ve CI süreci bulunmalı,
- veri/model/prompt sürümünü kaydetmeli,
- hata, latency ve maliyeti izlemeli,
- güvenlik ve gizlilik sınırlarını açıklamalı,
- canlı demo veya kolay kurulum sunmalı.

### Başvuru hazırlığı

- CV'yi hedef role göre iki sürüm hazırla:
  - AI/ML Engineer
  - Python Backend veya Data
- Üç güçlü projeyi GitHub profilinde sabitle.
- Her proje için iki dakikalık ve on dakikalık anlatım hazırla.
- Haftada iki mock interview yap.
- SQL ve algoritma pratiğini artır.
- ML system design sorularına hazırlan.
- Başvuruları mezuniyeti beklemeden başlat.

### Teknik mülakat konuları

- Python veri yapıları ve karmaşıklık
- Fonksiyon, class, iterator ve generator
- SQL JOIN, aggregation ve window function
- Train/test, cross-validation ve leakage
- Metrik seçimi
- Overfitting ve regularization
- Gradient descent ve backpropagation
- RAG bileşenleri ve hata analizi
- API, veri tabanı, cache ve queue
- Test, Docker, CI ve gözlemlenebilirlik

---

## 8. Çeyrek — Haziran–Ağustos 2028

### Amaç

Yeni konu toplamayı azaltıp portföyü, mülakat performansını ve başvuru sayısını yükseltmek.

### Yapılacaklar

- Bitirme projesini kararlı sürüme getir.
- En güçlü üç projede kurulum sorunlarını temizle.
- README'lere mimari şema, demo ve ölçüm sonuçları ekle.
- Eski ve zayıf projeleri GitHub profilinden kaldır veya arşivle.
- Düzenli iş ve staj başvurusu yap.
- Başvuruların sonucunu tabloyla takip et.
- Her ret veya mülakat sonrası eksik analizi yap.
- Teknik ve davranışsal mock interview sürdür.
- Mezuniyet sonrası ilk 90 günlük öğrenme planını hazırla.

### Mezuniyet hedefi

- 3 güçlü ve açıklanabilir proje
- 1 gerçek kullanıcı, staj, araştırma veya açık kaynak deneyimi
- Canlı çalışan en az 1 uygulama
- Test ve CI bulunan repository'ler
- AI/ML ile birlikte backend temeli
- Düzenli başvuru ve mülakat pratiği

---

## Üniversite derslerinde öncelik

Aşağıdaki dersler AI engineering için doğrudan değerlidir:

1. Veri yapıları ve algoritmalar
2. Olasılık ve istatistik
3. Lineer cebir
4. Veri tabanı
5. İşletim sistemleri
6. Bilgisayar ağları
7. Yazılım mühendisliği
8. Makine öğrenmesi
9. Optimizasyon

Bu dersler sadece sınav için çalışılmaz. Her birinin bir kavramı projeye bağlanır:

- Veri tabanı → uygulamanın PostgreSQL şeması
- Ağlar → HTTP, timeout ve retry
- İşletim sistemi → process, memory ve container
- Algoritmalar → veri işleme ve retrieval maliyeti
- İstatistik → deney ve model değerlendirme
- Yazılım mühendisliği → test, modülerlik ve CI

## Haftalık çalışma sistemi

Okul döneminde örnek 10 saat:

| Alan | Süre |
|---|---:|
| Ana teknik konu | 3 saat |
| Proje geliştirme | 4 saat |
| Matematik, SQL veya algoritma | 1.5 saat |
| İngilizce doküman ve teknik yazı | 1 saat |
| Haftalık değerlendirme | 0.5 saat |

Sınav haftasında tamamen bırakmak yerine 3–4 saatlik koruma programı uygula:

- Bir saat tekrar
- İki saat proje bakımı
- Bir saat SQL veya algoritma

Yazın 15–25 saatlik staj veya proje temposu kullanılabilir.

## Algoritma ve mülakat planı

İlk 12 ay:

- Haftada 2 kaliteli problem
- Array, string, hash map, stack, queue
- Sorting, binary search, recursion
- Tree ve graph temelleri
- Big-O analizi

Son 12 ay:

- Haftada 3–5 problem
- Tree, graph ve heap
- Sliding window ve two pointers
- Backtracking
- Temel dynamic programming
- Zaman sınırlı mock interview

Amaç problem sayısı biriktirmek değil; çözümü açıklamak, karmaşıklığı hesaplamak ve temiz kod
yazmaktır.

## İngilizce ve iletişim

Her hafta:

- Bir resmi dokümantasyon sayfası İngilizce oku.
- Öğrendiğin konuyu beş cümleyle İngilizce özetle.
- Proje README'sinin en az bir bölümünü İngilizce yaz.
- Ayda bir projeyi sesli olarak anlat.

Mezuniyet sonunda teknik doküman okuyabilmek ve projeyi İngilizce anlatabilmek, ayrı bir kurs
sertifikasından daha değerlidir.

## Portföy standardı

Her ana projede şunlar bulunmalı:

- Problem tanımı
- Kullanılan veri ve lisans bilgisi
- Başarı metriği ve baseline
- Kurulum komutları
- Tekrarlanabilir çalışma akışı
- Testler
- CI
- Mimari açıklama
- Deney sonuçları
- Hata analizi
- Sınırlamalar
- Örnek kullanım
- Ekran görüntüsü veya kısa demo

On küçük tutorial yerine üç güçlü proje hedeflenir.

## Sertifika ve kurs politikası

- Sertifika yalnızca düzen sağlıyorsa kullanılmalı.
- Aynı konuda art arda birden fazla kurs izlenmemeli.
- Her kurs bir proje veya ölçülebilir uygulamayla kapanmalı.
- Öğrenme süresinin en az yarısı kod ve proje olmalı.
- Resmi dokümantasyon, kullanılan aracın ana referansı olmalı.

## Kullanılacak ana teknoloji seti

### Temel

- Python
- Git ve GitHub
- Linux veya WSL
- uv veya benzeri dependency yönetimi
- pytest, Ruff ve mypy

### Veri ve ML

- NumPy
- pandas
- SQL ve PostgreSQL
- Matplotlib veya Seaborn
- scikit-learn
- PyTorch
- MLflow

### AI uygulaması ve production

- Hugging Face ekosistemi
- Bir LLM API sağlayıcısı ve gerektiğinde açık kaynak model
- FastAPI ve Pydantic
- Docker ve Docker Compose
- Redis
- GitHub Actions
- Uygun olduğunda bir cloud platformu

Araç sayısını gereksiz büyütme. Yeni bir framework ancak mevcut projede açık bir ihtiyacı
çözüyorsa eklenir.

## Resmi kaynaklar

- [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
- [PyTorch Tutorials](https://docs.pytorch.org/tutorials/)
- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1)
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [Docker Get Started](https://docs.docker.com/get-started/)
- [MLflow Documentation](https://mlflow.org/docs/latest/)
- [GitHub Actions: Build and test code](https://docs.github.com/en/actions/tutorials/build-and-test-code)

## Son karar kuralı

Her üç ayın sonunda şu üç soruya cevap ver:

1. Çalışan hangi ürünü çıkardım?
2. Hangi teknik beceriyi projede kanıtladım?
3. Bir işveren bu çalışmayı neden önemsemeli?

Bu soruların cevabı zayıfsa yeni konuya geçmek yerine mevcut projeyi tamamla.
