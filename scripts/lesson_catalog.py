"""Ders bazında bağımsız görevler, tekrar soruları ve davranış sözleşmeleri."""

from __future__ import annotations

from typing import Any


def lesson(
    number: int,
    title: str,
    task: str,
    starter: str,
    cases: list[dict[str, Any]],
    recall: list[str],
    transfer: str,
    *,
    function: str | None = None,
) -> dict[str, Any]:
    return dict(
        number=number,
        title=title,
        task=task,
        starter=starter,
        cases=cases,
        recall=recall,
        transfer=transfer,
        function=function,
    )


def case(
    given: dict[str, Any],
    expected: Any = None,
    *,
    error: str | None = None,
    stdout: str | None = None,
) -> dict[str, Any]:
    return dict(given=given, expected=expected, error=error, stdout=stdout)


LESSONS = [
    lesson(
        0,
        "İlk çıktı",
        "İki satır yazdır: önce Merhaba Python!, sonra 12 + 8 işleminin sonucu.",
        "# TODO: İki print satırı yaz.\n",
        [case({}, stdout="Merhaba Python!\n20\n")],
        [
            "Kod hücresi ile Markdown farkı nedir?",
            '"20" ve 20 neyi temsil eder?',
            "Kernel yeniden başlayınca değişkenlere ne olur?",
        ],
        "Boş bir .py dosyasında öğrenme hedefini ve 7 * 6 sonucunu ayrı satırlarda yazdır.",
    ),
    lesson(
        1,
        "Değişkenler",
        "weekly_hours değerine 2 ekleyerek next_week_hours oluştur. "
        "student_name değerini değiştirmeden display_name değişkenine aktar.",
        'student_name = "Ada"\nweekly_hours = 8\n# --- COZUM ---\n# TODO\n',
        [
            case(
                {"student_name": "Ada", "weekly_hours": 8},
                {"next_week_hours": 10, "display_name": "Ada"},
            ),
            case(
                {"student_name": "Ece", "weekly_hours": 0},
                {"next_week_hours": 2, "display_name": "Ece"},
            ),
        ],
        [
            "Atama ne yapar?",
            "int ile str arasındaki fark nedir?",
            "x = x + 2 hangi değeri kullanır?",
        ],
        "Kendi profil kartını farklı değişkenlerle kur; "
        "iki değişkeni güncelleyip tiplerini açıkla.",
    ),
    lesson(
        2,
        "Yüzde ve bütçe",
        "budget ve expenses ile remaining ve used_percent hesapla. "
        "budget pozitif kabul edilir. Ayrıca subtotal ve discount_rate ile discount_amount ve "
        "final_total hesapla. Oran 0–100 arasındadır. Sonuçları yuvarlama.",
        "budget = 2000\nexpenses = 900\nsubtotal = 400\ndiscount_rate = 15\n"
        "# --- COZUM ---\n# TODO: Dört sonucu anlamlı ara işlemlerle hesapla.\n",
        [
            case(
                {"budget": 2000, "expenses": 900, "subtotal": 400, "discount_rate": 15},
                {"remaining": 1100, "used_percent": 45, "discount_amount": 60, "final_total": 340},
            ),
            case(
                {"budget": 100, "expenses": 0, "subtotal": 80, "discount_rate": 0},
                {"remaining": 100, "used_percent": 0, "discount_amount": 0, "final_total": 80},
            ),
            case(
                {"budget": 100, "expenses": 100, "subtotal": 200, "discount_rate": 25},
                {"remaining": 0, "used_percent": 100, "discount_amount": 50, "final_total": 150},
            ),
        ],
        ["%15 hangi kesirdir?", "-9 // 2 neden -5?", "Kullanılan ve kalan oran nasıl ilişkilidir?"],
        "Bir alışveriş için %0, %15, %25 indirim raporu yaz; "
        "%10 dışındaki bir örneği elle doğrula.",
    ),
    lesson(
        3,
        "Metin temizleme",
        "raw_name baş/son boşluklarından arındırılıp küçük harfe "
        "çevrilsin; her iç boşluk tire olsun. cleaned_name oluştur. "
        "message tam olarak Model: temiz-ad biçiminde olsun.",
        'raw_name = "  My Model  "\n# --- COZUM ---\n# TODO\n',
        [
            case(
                {"raw_name": "  My Model  "},
                {"cleaned_name": "my-model", "message": "Model: my-model"},
            ),
            case({"raw_name": "   "}, {"cleaned_name": "", "message": "Model: "}),
            case({"raw_name": "GPT"}, {"cleaned_name": "gpt", "message": "Model: gpt"}),
        ],
        [
            "strip neyi kaldırır?",
            "Metot çağırırken parantez neden gerekir?",
            "Slicing bitiş indeksini içerir mi?",
        ],
        "Farklı bir ürün adı ve dosya adı için temizleme/uzantı raporu üret.",
    ),
    lesson(
        4,
        "Girdi dönüşümü",
        "age_text tam sayı metnidir. next_age ve five_year_age oluştur. "
        "celsius_text sayısal metninden fahrenheit hesapla. Bu derste geçersiz metin "
        "ValueError üretebilir; yakalamayı 11. derste öğreneceksin.",
        'age_text = "20"\ncelsius_text = "25"\n# --- COZUM ---\n# TODO\n',
        [
            case(
                {"age_text": "20", "celsius_text": "25"},
                {"next_age": 21, "five_year_age": 25, "fahrenheit": 77},
            ),
            case(
                {"age_text": "0", "celsius_text": "-40"},
                {"next_age": 1, "five_year_age": 5, "fahrenheit": -40},
            ),
            case({"age_text": "abc", "celsius_text": "0"}, error="ValueError"),
        ],
        [
            "input hangi tipi döndürür?",
            'int("2.5") neden hata verir?',
            "Girdi, işlem ve çıktı katmanlarını göster.",
        ],
        "Boş dosyada gerçek input ile dikdörtgen alanı hesapla; sonra sabit girdilerle tekrar et.",
    ),
    lesson(
        5,
        "Liste işlemleri",
        "tasks en az iki eleman içerir. extra_task ekle; ikinci "
        "görevi replacement yap; ilk görevi pop ile completed_task içinde sakla. "
        "Kalan tasks listesini koru, sıralama.",
        'tasks = ["oku", "yaz"]\nextra_task = "tekrar"\nreplacement = "kodla"\n'
        "# --- COZUM ---\n# TODO\n",
        [
            case(
                {"tasks": ["oku", "yaz"], "extra_task": "tekrar", "replacement": "kodla"},
                {"tasks": ["kodla", "tekrar"], "completed_task": "oku"},
            ),
            case(
                {"tasks": ["a", "b", "c"], "extra_task": "d", "replacement": "B"},
                {"tasks": ["B", "c", "d"], "completed_task": "a"},
            ),
        ],
        ["append ve extend farkı?", "pop ne döndürür?", "sort ve sorted neyi değiştirir?"],
        "Karma görev: üç kitaplık liste, kitap fiyatları ve bütçeyle alışveriş raporu yaz. "
        "Henüz döngü veya fonksiyon kullanman gerekmiyor.",
    ),
    lesson(
        6,
        "Koşul sınırları",
        "score için label üret: 0–49 Başarısız; 50–69 Geçer; "
        "70–84 İyi; 85–100 Çok iyi. Aralık dışında Geçersiz. Uçlar dahildir.",
        "score = 69\n# --- COZUM ---\n# TODO: Önce geçerliliği kontrol et.\n",
        [
            case({"score": n}, {"label": label})
            for n, label in [
                (-1, "Geçersiz"),
                (0, "Başarısız"),
                (49, "Başarısız"),
                (50, "Geçer"),
                (69, "Geçer"),
                (70, "İyi"),
                (84, "İyi"),
                (85, "Çok iyi"),
                (100, "Çok iyi"),
                (101, "Geçersiz"),
            ]
        ],
        [
            "if ve elif farkı?",
            "0 <= x <= 100 uçları kapsar mı?",
            "Hiçbir dal çalışmazsa değişken tanımlanır mı?",
        ],
        "Kargo ücreti hesapla: negatif tutar geçersiz, 500 ve üzeri ücretsiz, diğerleri 40. "
        "-1, 0, 499, 500 için beklenen/gerçek tablo oluştur.",
    ),
    lesson(
        7,
        "Döngü akışı",
        "1 ile limit dahil bütün sayılar için labels listesi üret. "
        "3 ve 5 ortak katı PythonAI, yalnız 3 katı Python, yalnız 5 katı AI, "
        "diğerleri str(sayı) olsun. limit 0 ise boş liste.",
        "limit = 30\n# --- COZUM ---\n# TODO: Aralık ve koşul sırasını önce kağıtta izle.\n",
        [
            case({"limit": 0}, {"labels": []}),
            case({"limit": 1}, {"labels": ["1"]}),
            case(
                {"limit": 15},
                {
                    "labels": [
                        "1",
                        "2",
                        "Python",
                        "4",
                        "AI",
                        "Python",
                        "7",
                        "8",
                        "Python",
                        "AI",
                        "11",
                        "Python",
                        "13",
                        "14",
                        "PythonAI",
                    ]
                },
            ),
            case(
                {"limit": 30},
                {
                    "labels": [
                        "1",
                        "2",
                        "Python",
                        "4",
                        "AI",
                        "Python",
                        "7",
                        "8",
                        "Python",
                        "AI",
                        "11",
                        "Python",
                        "13",
                        "14",
                        "PythonAI",
                        "16",
                        "17",
                        "Python",
                        "19",
                        "AI",
                        "Python",
                        "22",
                        "23",
                        "Python",
                        "AI",
                        "26",
                        "Python",
                        "28",
                        "29",
                        "PythonAI",
                    ]
                },
            ),
        ],
        [
            "range(1, 31) son hangi sayıyı üretir?",
            "15 hangi koşullara uyar?",
            "continue ile break neyi durdurur?",
        ],
        "Sayı tahmin oyununu gerçek input ile kur. Doğru sayı ilk/üçüncü denemede bulunduğunda "
        "deneme sayısını doğrula; her turun state tablosunu yaz.",
    ),
    lesson(
        8,
        "Sözlük ve küme",
        "text küçük harfe çevrilsin ve split ile kelimelere ayrılsın. "
        "frequencies sözlüğü ve unique_count oluştur. Noktalama temizliği bu görevde yok.",
        'text = "Model veri MODEL"\n# --- COZUM ---\n# TODO\n',
        [
            case(
                {"text": "Model veri MODEL"},
                {"frequencies": {"model": 2, "veri": 1}, "unique_count": 2},
            ),
            case({"text": "  "}, {"frequencies": {}, "unique_count": 0}),
            case({"text": "x x x"}, {"frequencies": {"x": 3}, "unique_count": 1}),
        ],
        [
            "Eksik anahtarda get ne sağlar?",
            "Set tekrarları nasıl ele alır?",
            "Liste içinde dict alanına nasıl erişilir?",
        ],
        "Mesaj listesinden rol sayacı ve benzersiz kullanıcılar raporu çıkar.",
    ),
    lesson(
        9,
        "Fonksiyonla ortalama",
        "average(scores) sayı listesinin ortalamasını döndürsün. "
        "Boş liste için None dönsün. Girdiyi değiştirme; print yerine return kullan.",
        'def average(scores):\n    # TODO\n    raise NotImplementedError("09 görevini tamamla")\n',
        [
            case({"scores": [60, 80, 100]}, 80),
            case({"scores": []}, None),
            case({"scores": [0]}, 0),
            case({"scores": [-2, 3]}, 0.5),
        ],
        [
            "return ile print farkı?",
            "Boş listede bölmenin sonucu ne olur?",
            "Fonksiyon neden tek sorumluluk taşımalı?",
        ],
        "Karma görev: öğrenciler için ortalama ve etiket raporunu üç küçük fonksiyonla kur.",
        function="average",
    ),
    lesson(
        10,
        "Bağımsız mini proje",
        "invoice(items, discount_percent) toplam tutarı döndürsün. "
        "items içinde price ve quantity alanlı dictler bulunur. Oran 0–100; fiyat ve miktar "
        "negatifse ValueError. Boş sepet 0. Girdileri değiştirme.",
        "def invoice(items, discount_percent):\n    # TODO\n"
        '    raise NotImplementedError("10 görevini tamamla")\n',
        [
            case(
                {
                    "items": [{"price": 100, "quantity": 2}, {"price": 50, "quantity": 1}],
                    "discount_percent": 20,
                },
                200,
            ),
            case({"items": [], "discount_percent": 0}, 0),
            case({"items": [{"price": 80, "quantity": 2}], "discount_percent": 25}, 120),
            case({"items": [], "discount_percent": 101}, error="ValueError"),
            case(
                {"items": [{"price": -1, "quantity": 2}], "discount_percent": 0}, error="ValueError"
            ),
        ],
        [
            "Problemi hangi alt adımlara ayırırsın?",
            "Yüzde hesabının paydası nedir?",
            "I/O ile hesabı neden ayırırız?",
        ],
        "CLI kullanmadan input ile sipariş oluşturup fatura yazdır. Yeni gereksinim: "
        "indirimden sonra sabit kargo ücreti. Bu değişikliği bağımsız uygula.",
        function="invoice",
    ),
    lesson(
        11,
        "Hata teşhisi",
        "parse_minutes(text) int dönüşümü yapsın. Boş/geçersiz metin "
        "ve negatif dakika için ValueError; mesaj dakika kelimesi içersin. 0 geçerli.",
        "def parse_minutes(text):\n    # TODO\n"
        '    raise NotImplementedError("11 görevini tamamla")\n',
        [
            case({"text": " 15 "}, 15),
            case({"text": "0"}, 0),
            case({"text": "-1"}, error="ValueError"),
            case({"text": "abc"}, error="ValueError"),
            case({"text": ""}, error="ValueError"),
        ],
        [
            "Traceback en altta ne söyler?",
            "raise ve except farkı?",
            "Breakpoint üzerinde hangi değişkenlere bakarsın?",
        ],
        "labs/python/debugging içindeki bozuk hesabı önce testle göster; breakpoint ile düzelt.",
        function="parse_minutes",
    ),
    lesson(
        12,
        "Mutability",
        "with_skill(profile, skill) yeni dict ve bağımsız skills listesi "
        "döndürsün. Diğer alanlar korunsun. Orijinal değişmesin; skill zaten varsa tekrar ekleme.",
        "def with_skill(profile, skill):\n    # TODO\n"
        '    raise NotImplementedError("12 görevini tamamla")\n',
        [
            case(
                {"profile": {"name": "Ada", "skills": ["python"]}, "skill": "sql"},
                {"name": "Ada", "skills": ["python", "sql"]},
            ),
            case({"profile": {"skills": []}, "skill": "python"}, {"skills": ["python"]}),
            case({"profile": {"skills": ["python"]}, "skill": "python"}, {"skills": ["python"]}),
        ],
        ["Aliasing nedir?", "Shallow copy iç listeyi kopyalar mı?", "is ve == farkı?"],
        "İki iç listeli config üzerinde alias, shallow ve deep copy deneyini çıktılarla açıkla.",
        function="with_skill",
    ),
    lesson(
        13,
        "İç içe veri",
        "valid_totals(records) içinden usage.input ve usage.output "
        "toplamlarını liste olarak döndürsün. İki sayısı da negatif olmayan kayıtları al. "
        "Alanların mevcut olduğu kabul edilir. Girdiyi değiştirme.",
        "def valid_totals(records):\n    # TODO: Önce açık döngüyle çöz.\n"
        '    raise NotImplementedError("13 görevini tamamla")\n',
        [
            case(
                {
                    "records": [
                        {"usage": {"input": 10, "output": 2}},
                        {"usage": {"input": -1, "output": 3}},
                    ]
                },
                [12],
            ),
            case({"records": []}, []),
            case({"records": [{"usage": {"input": 0, "output": 0}}]}, [0]),
        ],
        [
            "Comprehension filtresi nerede?",
            "İç içe erişimi nasıl parçalara ayırırsın?",
            "Kısa kod her zaman daha okunabilir mi?",
        ],
        "Öğrenci/kurs verisinden geçen öğrencileri açık döngü ve comprehension ile çıkar.",
        function="valid_totals",
    ),
    lesson(
        14,
        "Fonksiyon sözleşmesi",
        "build_request(prompt, *, tags=None) prompt.strip() "
        "ile temizlenmiş prompt ve bağımsız tags listesi içeren dict döndürsün. "
        "Boş prompt ValueError; tags verilmezse yeni boş liste.",
        "def build_request(prompt, *, tags=None):\n    # TODO\n"
        '    raise NotImplementedError("14 görevini tamamla")\n',
        [
            case({"prompt": " hi ", "tags": ["x"]}, {"prompt": "hi", "tags": ["x"]}),
            case({"prompt": "hi"}, {"prompt": "hi", "tags": []}),
            case({"prompt": "  "}, error="ValueError"),
        ],
        ["Keyword-only ne sağlar?", "Mutable varsayılan neden paylaşılır?", "LEGB sırası nedir?"],
        "normalize → calculate → format biçiminde saf rapor hattı yaz. 21. dersle fonksiyon "
        "parametrelerini ve decorator kullanımını daha sonra genişlet.",
        function="build_request",
    ),
    lesson(
        15,
        "JSON doğrulama",
        "session_total(json_text) JSON listesinde her kaydın minutes "
        "alanını toplasın. minutes negatif olmayan int olmalı; bool kabul edilmez. "
        "Bozuk JSON, liste olmayan üst değer, eksik/yanlış alan ValueError. Boş liste 0.",
        "import json\n\ndef session_total(json_text):\n    # TODO\n"
        '    raise NotImplementedError("15 görevini tamamla")\n',
        [
            case({"json_text": '[{"minutes": 20}, {"minutes": 0}]'}, 20),
            case({"json_text": "[]"}, 0),
            case({"json_text": "{"}, error="ValueError"),
            case({"json_text": "{}"}, error="ValueError"),
            case({"json_text": '[{"minutes": true}]'}, error="ValueError"),
            case({"json_text": "[{}]"}, error="ValueError"),
            case({"json_text": '[{"minutes": -1}]'}, error="ValueError"),
        ],
        [
            "Parsing ile validation farkı?",
            "JSON array hangi tipe döner?",
            "Tuple JSON sonrası aynı tipte kalır mı?",
        ],
        "Oturumları geçici dosyaya yazıp oku. Olmayan dosya ile bozuk JSON için farklı "
        "hata mesajlarını gözlemle.",
        function="session_total",
    ),
    lesson(
        16,
        "Modül kullanımı",
        "mean_score(scores) statistics.mean kullanarak ortalama "
        "döndürsün; boş dizi için None. Ardından terminal/paket laboratuvarını tamamla.",
        "import statistics\n\ndef mean_score(scores):\n    # TODO\n"
        '    raise NotImplementedError("16 görevini tamamla")\n',
        [case({"scores": [10, 20]}, 15), case({"scores": []}, None)],
        ["Import nerede arar?", "python -m ne yapar?", "Sanal ortam ile paket farkı?"],
        "labs/python/terminal_paket_git.md adımlarını temiz ortamda uygula; kurulum kanıtını "
        "öğrenme günlüğüne kaydet.",
        function="mean_score",
    ),
    lesson(
        17,
        "Dataclass",
        "StudySession dataclass alanları topic: str ve minutes: int. "
        "Negatif minutes ve boş topic ValueError. hours property minutes / 60 döndürsün.",
        "from dataclasses import dataclass\n\n@dataclass\nclass StudySession:\n"
        "    topic: str\n    minutes: int\n\n"
        "    def __post_init__(self):\n        # TODO\n"
        '        raise NotImplementedError("17 görevini tamamla")\n',
        [
            case({"topic": "python", "minutes": 90}, 1.5),
            case({"topic": "python", "minutes": 0}, 0),
            case({"topic": "", "minutes": 5}, error="ValueError"),
            case({"topic": "python", "minutes": -1}, error="ValueError"),
        ],
        [
            "Class ve instance farkı?",
            "default_factory neden gerekir?",
            "Property ile saklanan alan farkı?",
        ],
        "Bağımsız oturum listeleri taşıyan iki Tracker oluştur ve composition seçimini açıkla.",
        function="StudySession",
    ),
    lesson(
        18,
        "Lazy generator",
        "batched(items, size) iterable girdisini en fazla size "
        "elemanlı bağımsız listelere ayırsın. Baştan list(items) yapma. Son eksik grubu "
        "da yield et. size <= 0 ValueError; boş girdi hiç grup üretmez.",
        "def batched(items, size):\n    # TODO\n"
        '    raise NotImplementedError("18 görevini tamamla")\n    yield\n',
        [
            case({"items": [1, 2, 3, 4, 5], "size": 2}, [[1, 2], [3, 4], [5]]),
            case({"items": [], "size": 3}, []),
            case({"items": [1], "size": 0}, error="ValueError"),
        ],
        [
            "Generator ne zaman çalışır?",
            "Tek tüketim ne demek?",
            "yield sonrası state nerede kalır?",
        ],
        "JSONL oku → geçersizi ayır → batch üret hattını bütün dosyayı belleğe almadan yaz.",
        function="batched",
    ),
    lesson(
        19,
        "Tip, test ve log",
        "parse_count(value: object) -> int: yalnız negatif "
        "olmayan int kabul et; bool dahil diğerleri ValueError. Başarılı durumda "
        'logging.getLogger("practice").info("count_validated") çağır. '
        "Üç oturum için labs/python/testing/README.md dosyasını izle.",
        "import logging\n\ndef parse_count(value: object) -> int:\n    # TODO\n"
        '    raise NotImplementedError("19 görevini tamamla")\n',
        [
            case({"value": 5}, 5),
            case({"value": 0}, 0),
            case({"value": True}, error="ValueError"),
            case({"value": -1}, error="ValueError"),
            case({"value": "3"}, error="ValueError"),
        ],
        [
            "Type hint çalışma zamanında kontrol eder mi?",
            "Testte Arrange/Act/Assert ne?",
            "Log seviyesi neyi değiştirir?",
        ],
        "Kendi fonksiyonun için parametrik test, tmp_path ile dosya testi ve caplog kontrolü yaz.",
        function="parse_count",
    ),
    lesson(
        20,
        "Bitirme projesine giriş",
        "summarize(records) içinde her kayıt model: str, "
        "tokens: int, ok: bool taşır ve geçerli kabul edilir. Model başına requests, tokens, "
        "successes toplamlarını dict olarak döndür. Girdiyi değiştirme. Bu kontrol yalnız "
        "küçük hazırlıktır; mezuniyet için projects/usage_analyzer teslimini tamamla.",
        "def summarize(records):\n    # TODO\n"
        '    raise NotImplementedError("20 görevini tamamla")\n',
        [
            case({"records": []}, {}),
            case(
                {
                    "records": [
                        {"model": "a", "tokens": 10, "ok": True},
                        {"model": "a", "tokens": 2, "ok": False},
                        {"model": "b", "tokens": 0, "ok": True},
                    ]
                },
                {
                    "a": {"requests": 2, "tokens": 12, "successes": 1},
                    "b": {"requests": 1, "tokens": 0, "successes": 1},
                },
            ),
        ],
        [
            "İş mantığı CLI katmanını bilmeli mi?",
            "Ortalama hangi toplamdan üretilir?",
            "Temiz ortam teslimi neyi kanıtlar?",
        ],
        "projects/independent_study_report/README.md içindeki bağımsız projeyi çözüm kodu "
        "olmadan tamamla.",
        function="summarize",
    ),
]
