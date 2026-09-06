# Traceback, breakpoint ve düzeltme

Ön koşul: 09 ve 11. `broken_budget.py` bilerek yanlış hesap yapar.

1. Proje kökünde `.\.venv\Scripts\python.exe -m pytest labs/python/debugging -q` çalıştır. Başlangıçta üç test başarısız olmalı. Beklenen ve gerçek değeri bul.
2. Return satırına breakpoint koy. VS Code'da **Python Debugger: Current File** ile başlat. Variables panelinde budget, spent, remaining değerlerini izle. Call Stack'te çağıran satıra dön; gelen argümanları açıkla.
3. Sonraki satıra ilerlemeden sonucun neden %55 olduğunu yaz. %45 hangi miktarın oranıdır?
4. En küçük düzeltmeyi yap ve aynı testleri çalıştır. Sıfır gider ve tüm bütçeyi kullanma sınırlarının neden gerekli olduğunu açıkla.
5. Yeni gereksinim: budget <= 0 için ValueError. Önce başarısız testi kendin ekle; sonra kodu değiştir.

Teslim: hata mesajı → kök neden → değişiklik → kontrol çıktısı. Ertesi gün farklı yüzde problemi çöz.
