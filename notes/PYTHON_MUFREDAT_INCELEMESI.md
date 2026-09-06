**Python öğrenme materyalleri: inceleme ve geliştirme önerisi**

**Uygulama notu:** Aşağıdaki metin ilk incelemenin tarihsel kaydıdır. Son kullanıcı isteğiyle
ayrı practice klasörü ve 21–28 ek notebookları kaldırıldı. Bağımsız görevler ve ders kontrolleri
00–20 çalışma kâğıtlarında birleştirildi; anlatım düzeltmeleri ve laboratuvarlar korundu.

İnceleme tarihi: 6 Eylül 2026. Kapsam: 00–20 arasındaki 21 ders ve 21 çalışma kâğıdı; bağımsız ve rehberli Python alıştırmaları; proje, test ve doğrulama düzeni. Notebook hücre numaraları 1'den başlar. Bu belge öneridir; müfredat değişiklikleri henüz uygulanmadı.

**Değerlendirme**

Mevcut içerik Python'a başlamak ve uygulama geliştirmeye hazırlanmak için iyi bir temel. Kısa ana notebookları okumak tek başına yeterli olmaz. Çalışma kâğıtlarını, bağımsız `.py` görevlerini ve bitirme projesini tamamlamak gerekir. En büyük geliştirme ihtiyacı, öğrencinin yanlış çözümünü zamanında fark etmesini sağlayan geri bildirim ve öğrendiğini yeni probleme aktarabilmesini ölçen görevlerdir.

“Python'u tamamen öğrenmek” yerine şu hedef kullanılmalı: yeni bir problemi parçalara ayırmak, dokümantasyon yardımıyla programı yazmak, hatasını bulmak, test etmek ve başka birinin çalıştırabileceği biçimde teslim etmek. Resmî Python Tutorial da tüm özellikleri kapsama iddiası taşımaz; programlama bilgisi olanlara yöneliktir. Burada Türkçe başlangıç anlatımını destekleyen başvuru kaynağı olarak kullanılmalı. [Python Tutorial](https://docs.python.org/3/tutorial/)

Öneriler, deponun README'sindeki AI engineering hedefini esas alır. SQL, veri analizi ve asenkron servis geliştirme yol haritasında sonraki aşamalarda yer alıyor; bunların hepsini başlangıç Python bölümüne taşımak gerekmez.

**Korunacak güçlü taraflar**

- Konu sırası çoğunlukla uygun: değişkenler → veri yapıları → koşullar/döngüler → fonksiyonlar → hata/nesne modeli → dosyalar/paketler → uygulama.
- Çalışma kâğıtları kısa ana derslerden çok daha ayrıntılı. LEGB, shallow/deep copy, mutable varsayılanlar, keyword-only parametreler, generator, parametrik test, `tmp_path` ve logging zaten var.
- Bağımsız `.py` görevleri ve ayrı rehberli sürümleri mevcut. Bunlar korunmalı.
- [07 döngüler çalışma kâğıdı](../notebooks/01_python/07_donguler_calisma_kagidi.ipynb), izleme tablosu, problem çözme adımları, hata avı, mini proje ve ertesi gün tekrar açısından diğer derslere iyi bir örnek.
- [20 bitirme projesi çalışma kâğıdı](../notebooks/01_python/20_python_bitirme_projesi_calisma_kagidi.ipynb), modüler JSONL analiz uygulaması, CLI, test, logging ve temiz kurulum için anlamlı teslim koşulları içeriyor. Proje tanımı var; `projects/` içinde henüz uygulama yok. Bu, eğitimin tamamlanması sırasında üretilecek çıktı.

**Önce ele alınacak bulgular**

| Öncelik | Bulgu ve kanıt | Önerilen değişiklik |
|---|---|---|
| 1 | [Bütçe alıştırması](../exercises/python/02_butce_hesaplayici.py), satır 16: kullanılan bütçe yerine kalan bütçenin yüzdesi hesaplanıyor. Mevcut veriyle sonuç yaklaşık %55; beklenen %45. | Görev açıklamasına beklenen ara sonuçlar ve farklı bütçe/gider örnekleri ekle. Öğrenci önce yanlışlığın nedenini açıklasın, ardından çözümünü düzeltsin. |
| 1 | [Not değerlendirme alıştırması](../exercises/python/06_not_degerlendirici.py), satır 12–21: 0, 69 ve 70 için `result` tanımlanmıyor; -1 ve 101 de anlaşılır biçimde reddedilmiyor. Bunları çalıştırarak doğruladım. | Her aralığın iki ucunu içeren test tablosu ekle: -1, 0, 49, 50, 69, 70, 84, 85, 100, 101. Üretilen etiketleri de görevle karşılaştır. |
| 1 | [02 çalışma kâğıdı](../notebooks/01_python/02_sayilar_ve_islemler_calisma_kagidi.ipynb), hücre 18: `subtotal / discount_rate`, indirim oranı 10 olduğu için tesadüfen doğru sonuç veriyor. | Aynı görevi %0, %15 ve %25 indirimle doğrulat. Tek örnekte doğru çıktıyı yeterlilik sayma. |
| 1 | [Test dosyası](../tests/test_token_cost.py) yalnızca hazır `calculate_token_cost` fonksiyonunu kontrol ediyor. Öğrenci alıştırmaları kontrol edilmiyor. | Öğrencinin kendi fonksiyonunu veya program çıktısını kontrol eden, ders bazında çalıştırılabilir kontroller ekle. Tamamlanmamış ileri dersler başlangıç öğrencisinin kontrolünü engellemesin. |
| 2 | [05 çalışma kâğıdı](../notebooks/01_python/05_listeler_calisma_kagidi.ipynb), hücre 21: hata açıklaması code hücresine düz metin yazılmış. | Her hata avında ayrı “Neden?” Markdown hücresi ve “Düzeltilmiş kod” hücresi sun. |
| 2 | [07 ana ders](../notebooks/01_python/07_donguler.ipynb), hücre 12: yarım `else if` denemesi bulunuyor. [07 çalışma kâğıdı](../notebooks/01_python/07_donguler_calisma_kagidi.ipynb), hücre 49: sayı aralığı ve birleşik koşul sırası üzerine geri bildirim gerekiyor. | `elif`, `range` bitiş sınırı ve hem 3'e hem 5'e bölünen sayıların önce kontrol edilmesini, küçük karşı örneklerle çalış. |
| 2 | [19 çalışma kâğıdı](../notebooks/01_python/19_typing_test_logging_calisma_kagidi.ipynb) typing, test ve logging'i tek derste topluyor. | Mevcut içeriği üç uygulama oturumuna ayır: tipler/doğrulama; pytest; logging/kalite. Yeni numaralandırma şart değil. |
| 2 | [20 çalışma kâğıdı](../notebooks/01_python/20_python_bitirme_projesi_calisma_kagidi.ipynb), hücre 6 ve 18: `@property`, `frozen=True` ve `argparse` için öncesinde uygulamalı hazırlık zayıf. | 17'ye property/frozen deneyi; bitirme projesi öncesine `main(argv)`, argümanlar ve çıkış kodları içeren küçük bir `.py` CLI görevi ekle. |

İlk tablodaki öğrenci denemeleri, öğretici örneklerin hataları olarak değerlendirilmemeli. Bunlar hangi konuda tekrar ve geri bildirim gerektiğini gösteriyor.

**Öğretici metin ve örneklerde düzeltilecek noktalar**

- [15 çalışma kâğıdı](../notebooks/01_python/15_dosyalar_ve_json_calisma_kagidi.ipynb), hücre 11: tuple'ın varsayılan olarak JSON'a çevrilemediği söyleniyor. Oysa `json.dumps((1, 2))` sonucu `[1, 2]` metnidir; geri okunduğunda `list` olur. Set ve özel sınıflarla aynı açıklamada ele alınmamalı. Yerelde de doğrulandı. [Python JSON dönüşümleri](https://docs.python.org/3/library/json.html)
- [19 çalışma kâğıdı](../notebooks/01_python/19_typing_test_logging_calisma_kagidi.ipynb), hücre 17: `tmp_path` alanının test biter bitmez temizlendiği ifadesi düzeltilmeli. Pytest varsayılan olarak son üç çalıştırmanın geçici dizinlerini tutar. [Pytest geçici dizin davranışı](https://docs.pytest.org/en/stable/how-to/tmp_path.html)
- [20 çalışma kâğıdı](../notebooks/01_python/20_python_bitirme_projesi_calisma_kagidi.ipynb), hücre 8: `parse_record`, `latency_ms` için `NaN` ve pozitif sonsuzluğu kabul ediyor; seçili hücreleri çalıştırarak doğrulandı. Sonlu sayı doğrulaması ve hata testleri eklenmeli. JSON yazımında `allow_nan=False` son kontrol olarak kullanılabilir. Python'ın varsayılan JSON ayrıştırıcısı bu özel değerleri kabul edebilir. [Python JSON davranışı](https://docs.python.org/3/library/json.html)
- [02 ana ders](../notebooks/01_python/02_sayilar_ve_islemler.ipynb), hücre 4: `//` için “bölümün tam kısmı” yerine aşağı yuvarlanan bölüm açıklaması kullanılmalı; `-9 // 2 == -5` eklenmeli. Aynı dersin çalışma kâğıdındaki doğru açıklamayla uyum sağlanmalı.
- [07 çalışma kâğıdı](../notebooks/01_python/07_donguler_calisma_kagidi.ipynb), hücre 26'daki `break` açıklaması, onu gerektiren hücre 24–25'teki alıştırmanın önüne alınmalı.

**Dersleri nasıl standartlaştırmalı?**

Ana notebook “kısa ders özeti”, çalışma kâğıdı “ayrıntılı çalışma ve pratik” olarak açıkça tanımlanmalı. Öğrenci aynı konuyu hangi sırayla çalışacağını tek bir ilerleme tablosunda görmeli.

1. Önceki derslerden üç kısa, bakmadan tekrar sorusu.
2. Yeni kavram ve çıktısı önceden tahmin edilen iki örnek.
3. İpuçları giderek azalan alıştırmalar: tamamlama → düzeltme → sıfırdan yazma.
4. Hata avında önce açıklama, sonra kod düzeltmesi.
5. Örnektekinden farklı veri veya gereksinimle bağımsız görev.
6. Normal, sınır ve geçersiz girdilerle sonuç kontrolü.
7. Ertesi gün ve bir hafta sonra kısa hatırlama görevi. Bunlar önerilen çalışma aralıklarıdır; zorlanılan konuya göre ayarlanabilir.

Başlangıçta beklenen/gerçek çıktı tablosu kullanılabilir. Fonksiyonlar öğrenildikten sonra basit `assert` kontrolleri, ardından pytest'e geçilebilir. Aynı davranışı farklı girdilerle sınamak için parametrik test uygundur. [Pytest parametrization](https://docs.pytest.org/en/stable/how-to/parametrize.html)

Her ders için ayrı ayrı kaydedilecek durumlar: “anlatımı çalıştım”, “yardımla çözdüm”, “bakmadan yeni örnek çözdüm”, “bir hafta sonra yapabildim”. Dersin kritik becerisi zorunlu olmalı: koşullarda sınırları doğru ele almak, döngülerde bitişi göstermek, fonksiyonlarda doğru değeri döndürmek gibi.

**Uygulama sırası**

| Aşama | Somut çıktı | Tamamlanma ölçütü |
|---|---|---|
| Önce mevcut 02–07 pratiği | Yüzde hesabı, koşul sınırları ve döngü takibi için kişisel tekrar görevleri | Farklı sayılarla, örneğe bakmadan doğru sonuç ve açıklama |
| 00–10'u güçlendirme | Ders bazında kontrol tabloları; açıklama/kod hücre ayrımı; 05 ve 10 sonrasında karma görev | Birden fazla konuyu birleştirerek bağımsız program yazma |
| 11–18'i güçlendirme | Breakpoint ile hata ayıklama; fonksiyon/paket uygulaması; küçük CLI | Bozuk `.py` programını teşhis etme ve notebook dışında çalıştırma |
| 19'u üç oturumda çalışma | Kendi koduna test, type hint ve logging ekleme | Bir hatayı önce başarısız testle gösterip sonra düzeltme |
| 20 rehberli bitirme projesi | `projects/usage_analyzer/` uygulaması ve örnek JSONL verisi | Mevcut notebook'taki teslim koşullarının gerçekten sağlanması |
| Bağımsız bitirme görevi | Farklı şemalı çalışma oturumu/harcama/sipariş analiz uygulaması | Çözüm kodu verilmeden kurulabilen, test edilen, README'si olan proje |

Bağımsız projede resmi dokümantasyona bakmak serbest olmalı. İlk deneme ve hata teşhisini öğrenci yapmalı; yardım aşamalı ipucuyla verilmeli. Son kontrolde çözümün tamamını yeniden kopyalamak yerine yeni bir gereksinim ekletilmeli.

**Python kapsamını sonradan genişletme**

| Sıra | Konular | Uygulama |
|---|---|---|
| Temellerden sonra | `*args`, `**kwargs`, argüman açma, fonksiyonu değer olarak kullanma, `lambda`/`key`, closure ve basit decorator | Farklı sıralama kuralları olan rapor; fonksiyon çağrısını saran küçük decorator |
| Dosya ve paketlerden sonra | `csv`, `datetime`, `collections.Counter/defaultdict`, temel `re`; `with` kullanımından kendi context manager'ına geçiş | Tarihli CSV kayıtlarından rapor çıkarma ve kaynak temizliğini gösterme |
| OOP'yi derinleştirme | Property, composition uygulaması, temel kalıtım/polimorfizm ve özel metotlar | Aynı işlemi farklı veri okuyucularıyla yapma; seçim nedenini açıklama |
| Proje geliştirme pratiği | Terminal, Git commit/diff, debugger, yerel paket kurulumu, bağımlılık yönetimi ve temiz kurulum | Paketi başka temiz ortamda kurup README komutunu çalıştırma |
| AI/veri hedefine geçiş | HTTP/API, durum kodları, timeout, kontrollü tekrar deneme; SQL/SQLite | API verisini okuyup doğrulama, kaydetme ve sorgulama |
| İhtiyaç oluştuğunda | `async/await`, sınırlı eşzamanlılık; temel zaman/bellek ölçümü ve algoritmik maliyet | Birden çok I/O işini karşılaştırma; ölçümle iyileştirme |

Paket pratiğinde mevcut `pyproject.toml` ve `src/` düzeni kullanılabilir; sıfırdan başka bir araç yığını kurmak gerekmez. Proje yapısı, paket yapılandırması ve dağıtım dosyalarının rolü için PyPA kılavuzu destekleyici kaynaktır. [PyPA paketleme rehberi](https://packaging.python.org/en/latest/tutorials/packaging-projects/)

Asenkron programlama, özellikle I/O bekleyen işler için sonraki bir genişleme olarak seçilmeli; başlangıç mezuniyet koşulu yapılmamalı. [Python asyncio](https://docs.python.org/3/library/asyncio.html)

Metaclass, descriptor ayrıntıları, ileri çoklu kalıtım veya C uzantıları bu aşamada öncelik değil. Başlangıç bölümünü tamamlamak için bütün Python ekosistemini öğrenmek gerekmiyor.

**Teknik kontrol sonuçları ve sınırları**

- Yerel `.venv` ile `python -m pytest`: **2 test geçti**. Bunlar öğrenci çözümlerinin tamamlandığını göstermiyor.
- `python -m mypy`: **2 kaynak dosyasında sorun yok**. Yapılandırma yalnızca `src` kapsamını kontrol ediyor.
- `python -m ruff check . --output-format concise`: **41 bulgu**. Bunların arasında noktalı virgül gibi biçim uyarıları ve devam eden öğrenci denemelerindeki sözdizimi hataları var; 41 ayrı öğrenme eksikliği anlamına gelmez.
- 42 notebook JSON olarak okundu; 280 kod hücresi sözdizimi açısından tarandı. İki hücrede sözdizimi hatası var: 05 çalışma kâğıdı hücre 21 ve 07 ana ders hücre 12. Tüm notebooklar baştan sona çalıştırılmadı; etkileşimli ve tamamlanmamış hücreler bulunuyor.
- Bütçe ve not alıştırmaları ile JSON tuple dönüşümü ve bitirme projesinin seçili doğrulama hücreleri ayrıca çalıştırıldı.
- [validate_notebooks.py](../scripts/validate_notebooks.py) tüm kod hücrelerini yürütüyor. [validate_workbooks.py](../scripts/validate_workbooks.py) `input(` veya `# TODO` içeren hücreleri çalıştırmıyor, ancak önce derliyor. Bu kontroller dosya/örnek doğrulaması yapar; öğrenci yanıtının doğruluğunu ölçen değerlendirme sistemi değildir.

İyileştirme sırasında örnek, öğrenci yanıtı, etkileşimli hücre ve beklenen hata için açık hücre etiketleri kullanılmalı. Tamamlanmamış yanıtları atlayan örnek kontrolü ile öğrencinin bitirdiği dersi değerlendiren kontrol ayrı sonuç vermeli; atlanan yanıt “başarılı” sayılmamalı. Öğrencinin önceki cevapları korunmalı ve toplu yeniden üretim kullanılmamalı.

Bu incelemede dersler, alıştırmalar ve mevcut öğrenci cevapları değiştirilmedi; yalnızca bu değerlendirme belgesi eklendi.
