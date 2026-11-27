# Python Çalışma Notları

Yapay zekâ ve makine öğrenmesi çalışmaları için Python temellerini tekrar ettiğim Türkçe notebook'lar, alıştırmalar ve küçük uygulamalar. Derslerde kavram anlatımı, örnekler ve uygulama görevleri var.

Devam çalışmaları için [NumPy](https://github.com/yag1zkarag0z/NUMPY) ve [pandas](https://github.com/yag1zkarag0z/PANDAS) notebook'larına bakabilirsin.

## Hızlı başlangıç (Windows / PowerShell)

VS Code içinde bu klasörü açın. Bu bilgisayarda kurulu olan `uv` ile terminalde:

```powershell
$env:UV_CACHE_DIR = "$PWD\.uv-cache"
uv venv --python 3.12 .venv
uv pip install --python .\.venv\Scripts\python.exe -r requirements.txt
.\.venv\Scripts\python.exe -m ipykernel install --user --name ai-roadmap --display-name "Python (AI Roadmap)"
```

VS Code sağ alttan interpreter olarak `.venv` seçin. Notebook açınca sağ üstteki kernel
menüsünden **Python (AI Roadmap)** seçin.

PowerShell aktivasyona izin vermezse yalnızca açık terminal oturumu için:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Çalışma sırası

Güncel düzen: 00–20 dersleri ve çalışma kâğıtları korunur. Bağımsız görevler ilgili çalışma
kâğıdının sonundaki kod hücresindedir; ayrı `practice` klasörü kullanılmaz. Cevabını kaydettikten
sonra proje kökünde `python scripts/check_lesson.py --lesson 6` gibi yalnız kendi dersini kontrol
et. [İlerleme tablosu](notes/python_ilerleme.md) ile yardımlı, bağımsız ve bir hafta sonraki
tekrarını ayrı kaydet. `labs/python/` altındaki debugger, CLI ve test uygulamaları ilgili
derslerde bağlantılıdır.

1. Hedefinize uygun planı seçin:
   - Genel aşamalar için [ana yol haritası](ROADMAP.md)
   - Python temeli olanlar için [hızlandırılmış plan](ROADMAP_DETAYLI.md)
   - Mezuniyete kadar gelişim için [iki yıllık plan](ROADMAP_2_YIL.md)
2. `notebooks/01_python/00_notebook_ve_ilk_kod.ipynb` ile başlayın.
3. Notebook'u sırayla çalıştırın; önce sonuçları tahmin edin.
4. `exercises/python/` altındaki görevleri kendiniz tamamlayın.
5. Takılırsanız kod, beklenti ve hata mesajıyla birlikte yardım isteyin.
6. Kontrolleri çalıştırın:

```powershell
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m mypy
```

## Proje düzeni

```text
notebooks/          Dersler; numaralı sırayla ilerleyin
exercises/          Çözmeniz gereken görevler
solutions/          Örnek çözümler
src/ai_roadmap/     Tekrar kullanılabilir uygulama kodu
tests/              Otomatik testler
data/raw/           Değiştirilmemiş ham veri
data/processed/     İşlenmiş veri
projects/           Projeler için ayrılmış klasör
notes/              Öğrenme günlüğü ve aktif tekrar notları
scripts/            Yardımcı üretim/doğrulama araçları
```

Python sonrasında [NumPy — adım adım](notebooks/02_numpy/00_numpy_adim_adim.ipynb)
notebook'una geçin. Beş oturuma ayrılan anlatım; küçük örnekler, altı alıştırma ve öğrenci
not raporu projesi içerir. Kurulum ve çalışma sırası için [NumPy rehberine](notebooks/02_numpy/README.md)
bakın. Ardından [Pandas — adım adım](notebooks/03_pandas/00_pandas_adim_adim.ipynb)
notebook'una geçin. Seçim, filtreleme, temizleme ve birleştirme konuları; alıştırmalar
ve CSV üzerinden sipariş özeti projesiyle çalışılır. [Pandas rehberi](notebooks/03_pandas/README.md)
kurulum ve çalışma sırasını açıklar. Sonraki aşamalar ana yol haritasında görünür.

## Öğrenme kuralı

- Zamanın %60'ı kod yazmaya, %25'i kavramları anlamaya, %15'i tekrar ve teste ayrılır.
- Kopyalamadan önce kodun çıktısı tahmin edilir.
- Her hata mesajı tamamen okunur ve hata küçük bir örnekte yeniden üretilir.
- Bir ders, alıştırmalar yardım almadan yapılmadan tamamlanmış sayılmaz.
- İlk geçişte yalnızca zorunlu hücreler tamamlanır; derinlik konuları kendi sırası gelince açılır.
