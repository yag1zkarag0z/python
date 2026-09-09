# Aşama 2 — NumPy

[NumPy — adım adım](00_numpy_adim_adim.ipynb), Python listeleri ve fonksiyonlarından
sayısal tablolara geçiş için hazırlanmıştır. NumPy ön bilgisi gerektirmez.

## Kurulum

Proje kökünde PowerShell terminalinden:

```powershell
uv pip install --python .\.venv\Scripts\python.exe --cache-dir .uv-cache -r requirements.txt
```

Notebook'ta kernel olarak aynı `.venv` ortamını seçin. Örnekler yalnız NumPy ve Python
standart kütüphanesini kullanır; dosya örneği geçici klasörde çalışır.

## Çalışma sırası

1. Bölüm 0–4: array, shape, boyut ve dtype.
2. Bölüm 5–8: indeksleme, dilimleme, maske, view/copy.
3. Bölüm 9–12: axis, reshape, broadcasting, keepdims.
4. Bölüm 13–16: birleştirme, sıralama, matris çarpımı, rastgele ve eksik veri.
5. Bölüm 17–19: kaydetme, karşılaştırma, öğrenci raporu projesi ve tekrar.

Her örneğin sonucunu önce tahmin edin, sonra tek girdiyi değiştirin. Kendi cevaplarınızı
`student-answer` etiketli boş kod hücrelerine yazın. Referans çözümler notebook'un sonundadır.
Referans kontrollerinin geçmesi kendi cevaplarınızın değerlendirildiği anlamına gelmez.
Mini projenin kontrol hücresinde `report_function = build_grade_report` yazarak kendi
fonksiyonunuzu aynı davranış kontrolleriyle sınayabilirsiniz.

Notebook yukarıdan aşağı çalışır. `Restart Kernel and Run All`, eski hücre durumunun
sonuçlara etkisini temizler. Tamamlanmış örnek çıktıları ilk okuma için kaydedilmiştir.
Yeniden çalıştırırken sonuçları tahmin etmek için hücre çıktılarını kapatabilirsiniz.
