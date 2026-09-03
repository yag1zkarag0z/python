# AI Engineering Yol Haritası

Önerilen tempo haftada 10–12 saattir. Süreler hedef değil tahmindir; geçiş koşulları daha
önemlidir. Bir aşamadan diğerine, ilgili bitirme projesini açıklayarak yazabildiğinizde geçin.

## Aşama 1 — Python ve yazılım temelleri (10–12 hafta)

Aşama 1 sıfırdan başlayan öğrenci için üç katmanlıdır:

1. **Başlangıç:** print, değerler, değişkenler, sayılar, metinler, girdi, listeler, koşullar,
   döngüler, dict/tuple/set ve temel fonksiyonlar
2. **Derinleştirme:** hata ayıklama, isim–nesne modeli, mutability, comprehensions, fonksiyon
   tasarımı, dosya/JSON, modül/paket, OOP/dataclass ve generator
3. **Profesyonel Python:** type hints, test, logging, kalite araçları ve modüler bitirme projesi

İleri kavramlar ilk haftaya sıkıştırılmaz; her konu yalnızca ön koşulu öğrenildikten sonra gelir.

**Geçiş projesi:** CSV/JSON girdisi alan, veriyi doğrulayan, rapor üreten ve testleri bulunan
bir komut satırı uygulaması.

## Aşama 2 — Veri, SQL ve matematik (5–7 hafta)

- NumPy: ndarray, broadcasting, axis, vektörizasyon
- pandas: temizleme, birleştirme, groupby, zaman serileri
- SQL: SELECT, JOIN, GROUP BY, CTE ve window functions
- Matplotlib/Seaborn ile doğru görselleştirme
- Lineer cebir: vektör, matris, dot product, norm ve özdeğer sezgisi
- Olasılık/istatistik: dağılım, beklenti, varyans, örnekleme ve hipotez testi
- Calculus: türev, kısmi türev, gradient ve chain rule

**Geçiş projesi:** Tekrarlanabilir veri temizleme ve keşifsel analiz hattı.

## Aşama 3 — Makine öğrenmesi (6–8 hafta)

- Problem çerçeveleme ve baseline
- Train/validation/test ve cross-validation
- Regression, classification, tree modelleri ve clustering
- Preprocessing, feature engineering ve sklearn Pipeline
- Doğru metrik seçimi, class imbalance ve threshold ayarı
- Overfitting, regularization, leakage ve distribution shift
- Hyperparameter tuning ve model açıklanabilirliği

**Geçiş projesi:** Veri sızıntısı olmayan, test edilmiş ve raporlanmış uçtan uca ML sistemi.

## Aşama 4 — PyTorch ve derin öğrenme (6–8 hafta)

- Tensor şekilleri, broadcasting ve cihaz yönetimi
- Forward pass, loss, gradient descent ve backpropagation
- Autograd, Dataset/DataLoader ve eğitim döngüsü
- MLP, CNN, embeddings, attention ve transformer
- Regularization, normalization, scheduler ve experiment tracking
- GPU belleği, mixed precision ve checkpoint

**Geçiş projesi:** Eğitim/değerlendirme hattı, kayıtlı model ve inference servisi.

## Aşama 5 — LLM engineering (6–8 hafta)

- Tokenization, embeddings ve transformer çalışma mantığı
- Model API'leri, yerel modeller ve structured output
- Prompt tasarımı; bağlam, araç kullanımı ve hata sınırları
- RAG: parçalama, retrieval, reranking ve kaynak gösterme
- Tool calling, agent döngüsü, state ve memory
- Offline/online eval, hallucination testleri ve güvenlik
- Fine-tuning, LoRA, quantization ve maliyet/gecikme optimizasyonu

**Geçiş projesi:** Kaynak gösteren, ölçülmüş retrieval kalitesi bulunan ve test setiyle
değerlendirilen bir RAG uygulaması.

## Aşama 6 — Production AI (6–8 hafta)

- FastAPI, validation ve asenkron I/O
- PostgreSQL, Redis, queue ve background jobs
- Docker, image katmanları ve Compose
- Authentication, secret yönetimi ve rate limiting
- Unit/integration/end-to-end test
- CI/CD, deployment, logging, tracing ve monitoring
- Model/prompt/data versioning, rollback ve maliyet takibi

**Bitirme projesi:** Docker ile paketlenmiş, API ve arayüzü olan, gözlemlenebilir, testleri
CI'da çalışan ve gerçek kullanıcı problemine odaklanan bir AI ürünü.

## Haftalık çalışma döngüsü

| Gün | Çalışma |
|---|---|
| 1 | Yeni kavram ve küçük deneyler |
| 2 | Notebook örneklerini değiştirerek tekrar |
| 3 | Alıştırmalar |
| 4 | Mini proje |
| 5 | Test, refactor, not çıkarma ve eksik kapatma |
