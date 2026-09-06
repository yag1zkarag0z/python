# Terminal, paket ve Git uygulaması

Ön koşul: 11–16. Komutları proje kökünde PowerShell ile çalıştır.

```powershell
.\.venv\Scripts\python.exe -c "import sys; print(sys.executable)"
uv pip install --python .\.venv\Scripts\python.exe -e .
.\.venv\Scripts\python.exe -c "from ai_roadmap import calculate_token_cost; print(calculate_token_cost(500000, 250000, 2.0, 8.0))"
```

Beklenen maliyet 3.0. `src/ai_roadmap/__init__.py`, `token_cost.py` ve `pyproject.toml` dosyalarında import adı, dağıtım adı ve kaynak dizini ilişkisini açıkla. Editable kurulum kaynak değişikliğini kurulu pakete yansıtır. `python -m` seçilen interpreter ile modülü çalıştırır.

Bağımsız görev: `exercises/python/my_package/` altında `conversions.py` ve `app.py` oluştur. İlki dakika → saat fonksiyonunu tanımlasın. İkincisi import edip kullansın; girişini `if __name__ == '__main__':` ile koru. Import sırasında input/print olmamalı. Aynı adlı yerel dosyanın bir modülü gölgelemesini küçük deneyle göster.

**Temiz ortam kanıtı:**

```powershell
uv venv --python 3.12 .venv-learning-check
uv pip install --python .\.venv-learning-check\Scripts\python.exe -r requirements.txt
uv pip install --python .\.venv-learning-check\Scripts\python.exe -e .
.\.venv-learning-check\Scripts\python.exe -m pytest
```

Bu komutlar paket indirmeyi gerektirebilir. Sürüm aralıkları birebir aynı çözülmüş sürümleri garanti etmez. Uygulama paylaşırken kurulum aracının kilit dosyası yaklaşımını da öğren. Yeni bağımlılığı tanım dosyasına kaydet; standart kütüphane modüllerini ayrıca kurma.

**Git uygulaması:** `git status --short` ve `git diff -- exercises/python/my_package` çalıştır. Yalnız kendi görevini stage et; diff'i okuyup somut commit mesajı yaz:

```powershell
git add -- exercises/python/my_package
git diff --cached
git commit -m "Add minute conversion exercise"
```

`.venv`, önbellek ve anahtarları commit'e dahil etme. Bu öğrenci laboratuvarıdır; müfredat güncellemesi otomatik commit yapmaz. Teslim: temiz kurulum çıktısı, import açıklaması ve kendi değişikliğinin diff'i.
