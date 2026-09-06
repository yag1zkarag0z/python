# 19. ders: üç ayrı uygulama oturumu

**Oturum 1 — Tip ve doğrulama.** counts.py içindeki object → int sınırını oku. bool neden ayrıca reddedilir? 19. ?al??ma k???d?n?n ba??ms?z görevini yaz; logunu üçüncü oturumda tamamlayabilirsin. `.\.venv\Scripts\python.exe -m mypy --strict labs/python/testing/counts.py` çalıştır. Type hint dış veriyi tek başına doğrulamaz.

**Oturum 2 — Test ve dosya.** Parametrization, raises, fixture ve tmp_path örneklerini çalıştır:

```powershell
.\.venv\Scripts\python.exe -m pytest labs/python/testing -q
```

Fixture ortak kurulum sağlar; testler birbirinin state'ini kullanmaz. tmp_path ayrı dizin sağlar; pytest varsayılan olarak son üç çalıştırmanın dizinlerini tutar. Kendi JSON okuma fonksiyonun için normal, eksik dosya, bozuk JSON ve yanlış alan testleri yaz. Önce başarısız test, sonra en küçük düzeltme.

**Oturum 3 — Logging ve kalite.** caplog ile INFO olayını, invalid durumda dosya oluşmadığını doğrula. Ham kullanıcı girdisi yerine olay ve güvenli bağlam yaz. Görevindeki başarı logunu tamamla:

```powershell
.\.venv\Scripts\python.exe scripts/check_lesson.py --lesson 19
.\.venv\Scripts\python.exe -m ruff check labs/python/testing
```

Ek görev: HTTP istemcisini fonksiyon parametresi yaparak sahte bağımlılıkla test et; pytest monkeypatch ile aynı fikri karşılaştır. Testi iç satırlara değil dış davranışa bağla.

Teslimler: kendi tipli fonksiyonun; normal/sınır/hata testlerin; log kontrolü ve araç çıktıları. Hazır örneklerin geçmesi bunların yerine geçmez.
