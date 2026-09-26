# Aşama 3 — Pandas

[Pandas — adım adım](00_pandas_adim_adim.ipynb), NumPy sonrasında isimli sütunlarla
veri seçme, temizleme ve özetleme çalışmasıdır. Örnek veriler kurmacadır.

## Kurulum

Proje kökünde PowerShell terminalinden:

```powershell
uv pip install --python .\.venv\Scripts\python.exe --cache-dir .uv-cache -r requirements.txt
```

Notebook kernel'i olarak aynı `.venv` ortamını seçin. Ders pandas 3.x içindir.
Örnekler internet bağlantısı istemez. Mini projenin CSV dosyası `data/orders.csv`
altında birlikte gelir. Notebook hem proje kökünden hem kendi klasöründen çalışır.
Dosya yazma örneği geçici klasör kullanır; ham verinin üzerine yazmaz.

## Çalışma sırası

1. Bölüm 0–3: kurulum, Series/DataFrame, veriyi tanıma, sütun seçme.
2. Bölüm 4–6: loc/iloc, filtreleme, sütun hesaplama ve güvenli atama.
3. Bölüm 7–10: sıralama, eksik değerler, metin/sayı/tarih dönüşümü, tekrarlar.
4. Bölüm 11–13: groupby, concat/merge, CSV okuma ve yazma.
5. Bölüm 14–16: NumPy bağlantısı, mini proje, çıkış kontrolü.

Bunlar sabit günlük hedefler değildir. Bir oturumda ihtiyaç duyduğun kadar ilerle.
Her kavram önce açıklanır, ardından küçük örnek ve alıştırma gelir.
`student-answer` etiketli hücrelere kendi kodunu yaz. İlk görevler ipuçludur;
ilerledikçe ipuçları azalır. Çözümler en sonda, ayrı değişkenlerle yer alır.

Örnek ve referans çözüm kontrollerinin geçmesi, boş öğrenci hücrelerinin
tamamlandığı anlamına gelmez. Mini projenin `check_order_summary` kontrolü,
kendi `build_order_summary` fonksiyonun varsa onu da sınar.

`Restart Kernel and Run All` ile temiz başlangıçtan çalıştırabilirsin.
Kaydedilmiş çıktılar ilk okumayı kolaylaştırır; tahmin ederken çıktıyı kapat.
Sonraki aşama görselleştirme ve keşifsel veri analizi; NumPy/Pandas tekrarları
bu uygulamalar içinde devam eder.
