# Notebook'tan komut satırına

Ön koşul: 16 ve 19. Bitirme projesinden önce tamamla.

```powershell
.\.venv\Scripts\python.exe labs/python/cli/hello_cli.py --help
.\.venv\Scripts\python.exe labs/python/cli/hello_cli.py --minutes 90
.\.venv\Scripts\python.exe -m pytest labs/python/cli -q
```

`main(argv)` testte girdi listesini alır; terminal çağrısında gerçek argümanları okur. `raise SystemExit(main())` dönüş kodunu işletim sistemine taşır. Başarı 0, geçersiz CLI argümanı 2. PowerShell'de `$LASTEXITCODE` ile gözlemle.

1. Çıktıları önceden tahmin et. Eksik argüman, abc ve -1 dene.
2. `--unit` seçeneğini kendin ekle: hours/minutes; varsayılan hours. Önce test yaz.
3. Ayrı bir dosyada `--input` JSON dosyası alıp kayıt sayısını yazdıran CLI kur. Hesaplamayı argparse/print kodundan ayır.
4. Dosya yoksa anlaşılır hata ve sıfır olmayan çıkış kodu; boş listede 0 kayıt; bozuk JSON'da hata bekle. Bunları tmp_path ile test et.

Teslim: bağımsız CLI, testler ve kopyalanıp çalıştırılabilen komut.
