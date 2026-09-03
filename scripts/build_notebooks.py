"""Başlangıç dostu Aşama 1 Python notebook'larını üretir.

Notebook'lar öğrencinin cevaplarını içerebileceği için mevcut dosyaların üzerine varsayılan
olarak yazılmaz. Bilinçli yeniden üretim için `--force` kullanılır.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from textwrap import dedent
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_DIR = ROOT / "notebooks" / "01_python"


def source(text: str) -> list[str]:
    cleaned = dedent(text).strip("\n") + "\n"
    return cleaned.splitlines(keepends=True)


def md(text: str) -> dict[str, Any]:
    return {"cell_type": "markdown", "metadata": {}, "source": source(text)}


def code(text: str, *tags: str) -> dict[str, Any]:
    metadata: dict[str, Any] = {}
    if tags:
        metadata["tags"] = list(tags)
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": metadata,
        "outputs": [],
        "source": source(text),
    }


def header(
    number: str,
    title: str,
    level: str,
    duration: str,
    prerequisite: str,
    goals: list[str],
) -> dict[str, Any]:
    goal_lines = "\n".join(f"- {goal}" for goal in goals)
    return md(
        f"""
        # {number} — {title}

        **Bölüm:** {level}  
        **Tahmini süre:** {duration}  
        **Ön koşul:** {prerequisite}

        ## Bu derste

        {goal_lines}

        > Çalışma kuralı: Her kod hücresinde önce çıktıyı tahmin et, sonra `Shift + Enter` ile
        > çalıştır. Orijinal örneğin altına yeni hücre ekleyerek tek bir şeyi değiştir.
        """
    )


def finish(checks: list[str], next_lesson: str) -> dict[str, Any]:
    check_lines = "\n".join(f"- [ ] {item}" for item in checks)
    return md(
        f"""
        ## Ders sonu kontrolü

        {check_lines}

        Kutuların hepsine dürüstçe işaret koyamıyorsan aynı konudan iki yeni örnek daha yaz.

        **Sonraki ders:** {next_lesson}
        """
    )


def write_notebook(filename: str, cells: list[dict[str, Any]], *, force: bool) -> None:
    path = NOTEBOOK_DIR / filename
    if path.exists() and not force:
        raise FileExistsError(f"{path} zaten var. Üzerine yazmak için --force kullanın.")

    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python (AI Roadmap)",
                "language": "python",
                "name": "ai-roadmap",
            },
            "language_info": {
                "codemirror_mode": {"name": "ipython", "version": 3},
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.12",
            },
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    path.write_text(json.dumps(notebook, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def build_lessons() -> dict[str, list[dict[str, Any]]]:
    return {
        "00_notebook_ve_ilk_kod.ipynb": [
            header(
                "00",
                "Notebook kullanımı ve ilk Python kodu",
                "A — Başlangıç",
                "30–40 dakika",
                "Yok",
                [
                    "Yazı ve kod hücrelerini ayırmak",
                    "Bir kod hücresini çalıştırmak",
                    "`print` ile ekrana bilgi yazdırmak",
                    "Tahmin ederek çalışma alışkanlığı kazanmak",
                ],
            ),
            md("""
            ## Notebook nedir?

            Notebook, anlatım ile çalıştırılabilir kodu aynı dosyada birleştirir. Bu hücre bir
            **yazı hücresidir**. Altındaki hücre ise **kod hücresidir**.

            Kod hücresini çalıştırmak için solundaki `▶` düğmesine basabilir veya hücre seçiliyken
            `Shift + Enter` kullanabilirsin. Çıktı hücrenin altında görünür.
            """),
            code("""
            print("Merhaba Python!")
            """),
            md("""
            ## İlk deney

            `print`, parantezin içindeki değeri ekrana gösterir. Aşağıdaki hücreyi çalıştırmadan
            önce kaç satır çıktı oluşacağını tahmin et.
            """),
            code("""
            print("Bugün Python öğrenmeye başladım.")
            print("Hedefim AI Engineer olmak.")
            print("Kod yazarak öğreneceğim.")
            """),
            md("""
            ## Metin ve sayı farklı görünür

            Tırnak içindeki içerik metindir. Sayılar tırnaksız yazılabilir. Şimdilik yalnızca
            farkı gözlemle; veri tiplerini sonraki derste ayrıntılı öğreneceğiz.
            """),
            code("""
            print("10")
            print(10)
            print(2 + 3)
            """),
            md("""
            ## Senin sıran

            Aşağıya `+ Code` ile yeni hücre ekle ve üç satır yazdır:

            1. Adın
            2. Öğrenme hedefin
            3. `12 + 8` işleminin sonucu

            Kodu kopyalama; kendin yaz. Bir yazım hatası yaparsan silmeden önce hata mesajını oku.
            """),
            finish(
                [
                    "Kod hücresini çalıştırabiliyorum.",
                    "Çıktının nerede göründüğünü biliyorum.",
                    "Üç farklı `print` satırını kendim yazdım.",
                ],
                "01 — Değerler, değişkenler ve temel tipler",
            ),
        ],
        "01_degerler_degiskenler_tipler.ipynb": [
            header(
                "01",
                "Değerler, değişkenler ve temel tipler",
                "A — Başlangıç",
                "45–60 dakika",
                "00 numaralı notebook",
                [
                    "Bir değere anlamlı isim vermek",
                    "`int`, `float`, `str`, `bool` ve `None` tiplerini tanımak",
                    "Bir değişkeni yeniden atamak",
                    "Anlaşılır değişken isimleri seçmek",
                ],
            ),
            md("""
            ## Değişken: bir değere verdiğimiz isim

            Eşittir işareti matematikteki eşitlikten farklıdır. Sağdaki değer hesaplanır ve soldaki
            isme atanır. Aşağıdaki kodu "age ismine 20 değerini ata" diye oku.
            """),
            code("""
            age = 20
            name = "Yagoda"

            print(name)
            print(age)
            """),
            md("""
            ## Temel veri tipleri

            - `int`: tam sayı — `20`
            - `float`: ondalıklı sayı — `1.75`
            - `str`: metin — `"Python"`
            - `bool`: doğru/yanlış — `True`, `False`
            - `None`: henüz değer yok

            `type`, bir değerin tipini görmemizi sağlayan yerleşik bir Python aracıdır.
            """),
            code("""
            student_count = 12
            progress = 0.25
            course_name = "Python"
            is_completed = False
            certificate = None

            print(type(student_count))
            print(type(progress))
            print(type(course_name))
            print(type(is_completed))
            print(type(certificate))
            """),
            md("""
            ## Yeniden atama

            Bir isim daha sonra yeni bir değere atanabilir. Kod yukarıdan aşağı çalıştığı için son
            atama geçerlidir.
            """),
            code("""
            lesson_number = 1
            print(lesson_number)

            lesson_number = 2
            print(lesson_number)
            """),
            md("""
            ## İsimlendirme

            İyi isim ne tuttuğunu anlatır: `input_tokens`, `model_name`, `is_active`. Python'da
            kelimeler çoğunlukla alt çizgiyle ayrılır. İsim sayı ile başlayamaz ve boşluk içeremez.

            Kötü: `x`, `a1`, `sey`  
            Daha iyi: `user_age`, `total_cost`, `has_access`
            """),
            code("""
            # Alıştırma: değerleri kendine göre değiştir.
            student_name = "Yagoda"
            weekly_hours = 7
            wants_ai_career = True

            print("Öğrenci:", student_name)
            print("Haftalık saat:", weekly_hours)
            print("AI hedefi var mı?", wants_ai_career)
            """, "exercise"),
            finish(
                [
                    "Beş temel tipi örnekle gösterebiliyorum.",
                    "Atama ile karşılaştırmanın aynı şey olmadığını biliyorum.",
                    "Anlamlı üç değişken ismi yazabiliyorum.",
                ],
                "02 — Sayılar ve matematiksel işlemler",
            ),
        ],
        "02_sayilar_ve_islemler.ipynb": [
            header(
                "02",
                "Sayılar ve matematiksel işlemler",
                "A — Başlangıç",
                "45–60 dakika",
                "Değişkenler ve temel tipler",
                [
                    "Temel matematik operatörlerini kullanmak",
                    "`/`, `//` ve `%` farkını açıklamak",
                    "İşlem önceliğini parantezle açık hale getirmek",
                    "Basit bir maliyet hesabı kurmak",
                ],
            ),
            md("""
            ## Temel operatörler

            `+` toplama, `-` çıkarma, `*` çarpma, `/` bölme ve `**` üs alma için kullanılır.
            """),
            code("""
            print(8 + 2)
            print(8 - 2)
            print(8 * 2)
            print(8 / 2)
            print(8**2)
            """),
            md("""
            ## Üç farklı bölme işlemi

            - `/`: normal bölme
            - `//`: bölümün tam kısmı
            - `%`: bölmeden kalan

            Kalan operatörü tek/çift kontrolü ve zaman dönüşümlerinde sık kullanılır.
            """),
            code("""
            total_seconds = 3671
            hours = total_seconds // 3600
            remaining_seconds = total_seconds % 3600
            minutes = remaining_seconds // 60
            seconds = remaining_seconds % 60

            print(hours, "saat")
            print(minutes, "dakika")
            print(seconds, "saniye")
            """),
            md("""
            ## İşlem önceliği

            Çarpma ve bölme, toplama ve çıkarmadan önce yapılır. Doğru olsa bile okunması zor bir
            ifadede parantez kullanmak iyi pratiktir.
            """),
            code("""
            without_parentheses = 2 + 3 * 4
            with_parentheses = (2 + 3) * 4

            print(without_parentheses)
            print(with_parentheses)
            """),
            md("""
            ## Uygulama: ders çalışma yüzdesi

            Önce aşağıdaki sonucu tahmin et. Sonra `completed_lessons` değerini değiştir.
            """),
            code("""
            completed_lessons = 3
            total_lessons = 20
            progress_percent = completed_lessons / total_lessons * 100

            print("İlerleme yüzdesi:", progress_percent)
            """),
            md("""
            ## Bağımsız alıştırma

            Yeni hücrede bir alışveriş hesabı kur:

            - Ürün fiyatı `125.50`
            - Adet `3`
            - İndirim oranı `%10`
            - Önce ara toplamı, sonra indirimi, sonra ödenecek tutarı hesapla.

            Her ara sonucu ayrı ve anlamlı bir değişkende tut.
            """),
            finish(
                [
                    "Yedi temel matematik operatörünü kullanabiliyorum.",
                    "`//` ve `%` farkını kendi örneğimle açıklayabiliyorum.",
                    "Bir hesabı küçük ara adımlara bölebiliyorum.",
                ],
                "03 — Metinler ve f-string",
            ),
        ],
        "03_metinler_ve_fstring.ipynb": [
            header(
                "03",
                "Metinler ve f-string",
                "A — Başlangıç",
                "45–60 dakika",
                "Değişkenler ve temel işlemler",
                [
                    "String oluşturmak ve birleştirmek",
                    "Karakterlere indeks ve slice ile erişmek",
                    "Temel string metotlarını kullanmak",
                    "f-string ile okunabilir çıktı üretmek",
                ],
            ),
            md("""
            ## String oluşturma

            Metin tek veya çift tırnakla yazılır. Seçtiğin tırnak türünü tutarlı kullan.
            """),
            code("""
            language = "Python"
            goal = 'AI Engineer'

            print(language)
            print(goal)
            """),
            md("""
            ## Uzunluk, indeks ve slice

            İlk karakterin indeksi `0`dır. Negatif indeks sondan sayar. Slice ifadesinde bitiş
            indeksi dahil değildir.
            """),
            code("""
            text = "Python"

            print(len(text))
            print(text[0])
            print(text[-1])
            print(text[0:3])
            print(text[:4])
            """),
            md("""
            ## String metotları

            Metot, bir değerin üzerinde çağırdığımız hazır davranıştır. String değişmez; metotlar
            yeni string üretir. Sonucu kullanmak istiyorsak bir isme atarız.
            """),
            code("""
            raw_model_name = "  Example Model  "
            cleaned_name = raw_model_name.strip().lower().replace(" ", "-")

            print(raw_model_name)
            print(cleaned_name)
            """),
            md("""
            ## f-string

            Metin içine değişken yerleştirmenin en okunabilir yollarından biridir. String'in
            başına `f` gelir ve değerler süslü parantez içine yazılır.
            """),
            code("""
            student = "Yagoda"
            completed = 3
            total = 20

            print(f"{student}, {total} dersin {completed} tanesini tamamladı.")
            """),
            md("""
            ## Bağımsız alıştırma

            `full_name`, `city`, `weekly_hours` ve `goal` değişkenleri oluştur. Bunlarla iki
            satırlık tanıtım kartı yazdır. Sonra adı temizleyip baş harflerini büyütmek için
            `strip` ve `title` kullan.
            """),
            finish(
                [
                    "İndeks ile slice arasındaki farkı biliyorum.",
                    "En az dört string metodunu kullanabiliyorum.",
                    "f-string ile değişkenlerden cümle oluşturabiliyorum.",
                ],
                "04 — Kullanıcı girdisi ve tip dönüşümü",
            ),
        ],
        "04_girdi_ve_tip_donusumu.ipynb": [
            header(
                "04",
                "Kullanıcı girdisi ve tip dönüşümü",
                "A — Başlangıç",
                "45–60 dakika",
                "Sayılar ve metinler",
                [
                    "`input` sonucunun neden string olduğunu anlamak",
                    "`int`, `float` ve `str` dönüşümleri yapmak",
                    "Girdi–işlem–çıktı akışını kurmak",
                    "Etkileşimli bir `.py` dosyası çalıştırmak",
                ],
            ),
            md("""
            ## `input` her zaman metin döndürür

            Gerçek kullanım aşağıdaki gibidir. Notebook'un `Run All` akışını bekletmemesi için kodu
            burada çalıştırmıyoruz:

            ```python
            age_text = input("Yaşın: ")
            age = int(age_text)
            print(age + 1)
            ```

            Kullanıcı `20` yazsa bile ilk sonuç `"20"` metnidir.
            """),
            code("""
            simulated_input = "20"

            print(simulated_input)
            print(type(simulated_input))

            age = int(simulated_input)
            print(age + 1)
            print(type(age))
            """),
            md("""
            ## Temel dönüşümler

            Dönüştürülen metin uygun biçimde olmalıdır. `int("20")` çalışır fakat `int("yirmi")`
            hata verir. Hataları nasıl yöneteceğimizi 11. derste öğreneceğiz.
            """),
            code("""
            count_text = "12"
            price_text = "19.90"
            number = 42

            count = int(count_text)
            price = float(price_text)
            number_text = str(number)

            print(count, type(count))
            print(price, type(price))
            print(number_text, type(number_text))
            """),
            md("""
            ## Girdi → işlem → çıktı

            Küçük programları üç bölümde düşünmek problemi sadeleştirir.
            """),
            code("""
            # Girdi: kullanıcıdan gelmiş gibi simüle edilen metinler
            width_text = "8.5"
            height_text = "4"

            # İşlem
            width = float(width_text)
            height = float(height_text)
            area = width * height

            # Çıktı
            print(f"Dikdörtgen alanı: {area}")
            """),
            md("""
            ## Alıştırma dosyası

            `exercises/python/04_yas_hesaplayici.py` dosyasını tamamla. Notebook'tan farklı olarak
            bu dosyada gerçek `input` kullanacaksın. Terminalde şöyle çalıştır:

            ```powershell
            .\\.venv\\Scripts\\python.exe exercises\\python\\04_yas_hesaplayici.py
            ```
            """),
            finish(
                [
                    "`input` sonucunun tipini biliyorum.",
                    "Metni tam sayı ve ondalıklı sayıya dönüştürebiliyorum.",
                    "Programı girdi–işlem–çıktı olarak ayırabiliyorum.",
                ],
                "05 — Listeler",
            ),
        ],
        "05_listeler.ipynb": [
            header(
                "05",
                "Listeler",
                "A — Başlangıç",
                "60 dakika",
                "Değerler, indeks ve temel metotlar",
                [
                    "Birden fazla değeri listede tutmak",
                    "İndeks ve slice ile elemanlara erişmek",
                    "Listeye eleman eklemek, değiştirmek ve çıkarmak",
                    "Liste metotlarının sonucunu gözlemlemek",
                ],
            ),
            md("""
            ## Liste oluşturma ve erişim

            Liste sıralıdır ve değiştirilebilir. Farklı tipleri tutabilse de çoğunlukla aynı anlamı
            taşıyan değerleri bir arada kullanmak kodu anlaşılır kılar.
            """),
            code("""
            lessons = ["değişkenler", "sayılar", "metinler", "listeler"]

            print(lessons)
            print(lessons[0])
            print(lessons[-1])
            print(lessons[1:3])
            print(len(lessons))
            """),
            md("""
            ## Ekleme ve değiştirme

            `append` sona tek eleman ekler. Bir indeks üzerinden atama mevcut elemanı değiştirir.
            """),
            code("""
            tasks = ["notebook oku", "kod yaz"]
            tasks.append("alıştırma çöz")
            tasks[0] = "notebooku dikkatlice oku"

            print(tasks)
            """),
            md("""
            ## Eleman çıkarma

            `remove` verilen değeri, `pop` ise indeksteki elemanı çıkarır ve geri döndürür.
            Hangi davranışa ihtiyaç duyduğunu açıkça seç.
            """),
            code("""
            models = ["small", "temporary", "large"]
            models.remove("temporary")
            last_model = models.pop()

            print(models)
            print("Çıkarılan:", last_model)
            """),
            md("""
            ## Listeyi değiştiren ve yeni değer döndüren işlemler

            `sorted(values)` yeni liste üretir; `values.sort()` mevcut listeyi değiştirir. Bu farkı
            gözlemlemek ileride mutability konusuna hazırlık olacaktır.
            """),
            code("""
            scores = [70, 95, 80]
            sorted_scores = sorted(scores)

            print("Orijinal:", scores)
            print("Yeni sıralı:", sorted_scores)
            """),
            md("""
            ## Bağımsız alıştırma

            Bir haftalık çalışma görevleri listesi oluştur. En az dört görev ekle; ikinci görevi
            değiştir; son görevi `pop` ile çıkar; hem kalan listeyi hem çıkarılan görevi yazdır.
            Her işlemden önce listenin nasıl görüneceğini tahmin et.
            """),
            finish(
                [
                    "Liste oluşturup elemanlarına erişebiliyorum.",
                    "`append`, `remove` ve `pop` farkını biliyorum.",
                    "Bir işlemin orijinal listeyi değiştirip değiştirmediğini kontrol ediyorum.",
                ],
                "06 — Karşılaştırmalar ve koşullar",
            ),
        ],
        "06_karsilastirmalar_ve_kosullar.ipynb": [
            header(
                "06",
                "Karşılaştırmalar ve koşullar",
                "A — Başlangıç",
                "60 dakika",
                "Temel tipler ve listeler",
                [
                    "Karşılaştırmalardan Boolean sonuç üretmek",
                    "`and`, `or`, `not` kullanmak",
                    "`if`, `elif`, `else` ile karar vermek",
                    "Sınır değerlerini doğru ele almak",
                ],
            ),
            md("""
            ## Karşılaştırma operatörleri

            `==`, `!=`, `<`, `<=`, `>` ve `>=` bir karşılaştırma yapıp `True` veya `False` üretir.
            Atama için tek `=`, karşılaştırma için çift `==` kullanılır.
            """),
            code("""
            score = 75

            print(score == 75)
            print(score != 50)
            print(score >= 70)
            print(0 <= score <= 100)
            """),
            md("""
            ## Mantıksal operatörler

            `and` bütün koşulların, `or` en az bir koşulun doğru olmasını ister. `not` sonucu
            tersine çevirir.
            """),
            code("""
            has_completed_python = True
            has_completed_project = False

            print(has_completed_python and has_completed_project)
            print(has_completed_python or has_completed_project)
            print(not has_completed_project)
            """),
            md("""
            ## `if`, `elif`, `else`

            Koşullar yukarıdan aşağı kontrol edilir. İlk doğru bölüm çalışır ve diğerleri atlanır.
            Girinti Python sözdiziminin parçasıdır.
            """),
            code("""
            score = 84

            if score >= 85:
                result = "Çok iyi"
            elif score >= 70:
                result = "İyi"
            elif score >= 50:
                result = "Geçer"
            else:
                result = "Başarısız"

            print(result)
            """),
            md("""
            ## Önce geçerlilik kontrolü

            Aralık dışındaki değeri başarı etiketi vermeden önce ayırmak gerekir.
            """),
            code("""
            temperature = 2.5

            if temperature < 0 or temperature > 2:
                print("Geçersiz temperature")
            elif temperature > 1:
                print("Yaratıcılık yüksek")
            else:
                print("Yaratıcılık kontrollü")
            """),
            md("""
            ## Alıştırma

            `exercises/python/06_not_degerlendirici.py` dosyasını tamamla. Özellikle şu değerleri
            dene: `-1, 0, 49, 50, 69, 70, 84, 85, 100, 101`.
            """),
            finish(
                [
                    "Atama ile eşitlik kontrolünü ayırabiliyorum.",
                    "Birden fazla koşulu birleştirebiliyorum.",
                    "Sınır değerlerini ayrı ayrı test ediyorum.",
                ],
                "07 — Döngüler",
            ),
        ],
        "07_donguler.ipynb": [
            header(
                "07",
                "Döngüler",
                "A — Başlangıç",
                "60–75 dakika",
                "Listeler ve koşullar",
                [
                    "`for` ile koleksiyonları dolaşmak",
                    "`range` ve `enumerate` kullanmak",
                    "`while` döngüsünü güvenli kurmak",
                    "`break` ve `continue` ile akışı yönetmek",
                ],
            ),
            md("""
            ## `for` döngüsü

            Liste içindeki her değer sırayla `lesson` ismine atanır ve girintili bölüm çalışır.
            """),
            code("""
            lessons = ["değişken", "liste", "koşul"]

            for lesson in lessons:
                print("Çalışılan konu:", lesson)
            """),
            md("""
            ## `range` ve `enumerate`

            Belirli sayıda tekrar için `range`, hem sıra numarası hem değer için `enumerate`
            kullanılır.
            """),
            code("""
            for number in range(1, 4):
                print("Tekrar:", number)

            tasks = ["oku", "kodla", "tekrar et"]
            for position, task in enumerate(tasks, start=1):
                print(position, task)
            """),
            md("""
            ## Koşul ve döngü birlikte

            `continue` mevcut turu atlar. `break` döngüyü tamamen bitirir.
            """),
            code("""
            scores = [80, -1, 95, 100, 50]

            for score in scores:
                if score < 0:
                    print("Geçersiz değer atlandı")
                    continue
                if score == 100:
                    print("Tam puan bulundu")
                    break
                print("Puan:", score)
            """),
            md("""
            ## `while`

            Bir koşul doğru kaldığı sürece çalışır. Sonsuz döngüyü önlemek için koşulu değiştiren
            adım açıkça bulunmalıdır.
            """),
            code("""
            remaining_lessons = 3

            while remaining_lessons > 0:
                print("Kalan ders:", remaining_lessons)
                remaining_lessons = remaining_lessons - 1

            print("Çalışma tamamlandı")
            """),
            md("""
            ## Bağımsız alıştırma

            `1` ile `30` arasındaki sayıları dolaş. 3'e bölünenlerde `Python`, 5'e bölünenlerde
            `AI`, her ikisine bölünenlerde `Python AI` yazdır. Diğer sayıları normal yazdır.
            """),
            finish(
                [
                    "Listeyi indeks üretmeden dolaşabiliyorum.",
                    "`range` ve `enumerate` kullanımını ayırabiliyorum.",
                    "`while` koşulunun biteceğini gösterebiliyorum.",
                ],
                "08 — Dict, tuple ve set",
            ),
        ],
        "08_dict_tuple_set.ipynb": [
            header(
                "08",
                "Dict, tuple ve set",
                "A — Başlangıç",
                "75 dakika",
                "Listeler ve döngüler",
                [
                    "Anahtar–değer verisini dict ile temsil etmek",
                    "Sabit sıralı değerlerde tuple kullanmak",
                    "Benzersizlik ve üyelik için set kullanmak",
                    "İç içe veri yapılarını okumak",
                ],
            ),
            md("""
            ## Dictionary

            Dict, bir anahtarı bir değere bağlar. Anahtar üzerinden erişilir ve yeni anahtar
            atanarak güncellenir.
            """),
            code("""
            model = {
                "name": "small",
                "max_tokens": 512,
                "active": True,
            }

            print(model["name"])
            model["temperature"] = 0.2
            print(model)
            """),
            md("""
            ## Dict üzerinde döngü

            `items()` anahtar ve değeri birlikte verir. `get`, anahtar bulunmadığında varsayılan
            değer döndürebilir.
            """),
            code("""
            config = {"model": "small", "temperature": 0.2}

            for key, value in config.items():
                print(key, "=", value)

            print(config.get("timeout", 30))
            """),
            md("""
            ## Tuple

            Tuple sıralıdır fakat elemanları yeniden atanamaz. Değişmemesi gereken küçük değer
            gruplarında kullanılabilir.
            """),
            code("""
            image_size = (1920, 1080)
            width, height = image_size

            print(width)
            print(height)
            """),
            md("""
            ## Set

            Set tekrarları kaldırır ve hızlı üyelik kontrolü sağlar. Sırasına güvenilmez.
            """),
            code("""
            requested_tags = ["python", "ai", "python", "data"]
            unique_tags = set(requested_tags)

            print(unique_tags)
            print("ai" in unique_tags)
            """),
            md("""
            ## İç içe veri

            Gerçek API yanıtları sıklıkla dict ve listeleri bir arada kullanır. Erişimi her katmanı
            sırayla okuyarak çöz.
            """),
            code("""
            response = {
                "model": "small",
                "messages": [
                    {"role": "user", "content": "Merhaba"},
                    {"role": "assistant", "content": "Nasıl yardımcı olabilirim?"},
                ],
            }

            print(response["messages"][1]["content"])
            """),
            md("""
            ## Alıştırma

            Bir öğrenci profili dict'i oluştur. Ad, tamamlanan dersler listesi ve beceriler set'i
            içersin. Bir ders ekle, bütün alanları döngüyle yazdır ve benzersiz beceri sayısını bul.
            """),
            finish(
                [
                    "List, dict, tuple ve set seçimimi açıklayabiliyorum.",
                    "Dict alanlarını okuyup güncelleyebiliyorum.",
                    "İç içe list/dict erişimini parçalara ayırabiliyorum.",
                ],
                "09 — Fonksiyonlar",
            ),
        ],
        "09_fonksiyonlar.ipynb": [
            header(
                "09",
                "Fonksiyonlar",
                "A — Başlangıç",
                "75 dakika",
                "Koşullar, döngüler ve veri yapıları",
                [
                    "`def` ile fonksiyon tanımlamak",
                    "Parametre ve argümanı ayırmak",
                    "`return` ile sonuç döndürmek",
                    "Küçük ve tek amaçlı fonksiyonlar yazmak",
                ],
            ),
            md("""
            ## İlk fonksiyon

            Fonksiyon bir işleme isim verir. Tanımlamak kodu çalıştırmaz; çağrı yapıldığında gövde
            çalışır.
            """),
            code("""
            def greet():
                print("Merhaba Python öğrencisi!")


            greet()
            greet()
            """),
            md("""
            ## Parametre ve argüman

            `name` tanımdaki parametredir. `"Yagoda"` çağrıda verilen argümandır.
            """),
            code("""
            def greet_student(name):
                print(f"Merhaba {name}!")


            greet_student("Yagoda")
            greet_student("Ada")
            """),
            md("""
            ## `return` ile sonuç döndürmek

            `print` ekrana yazar. `return`, sonucu çağıran koda verir; böylece sonuç başka hesapta
            kullanılabilir.
            """),
            code("""
            def calculate_area(width, height):
                area = width * height
                return area


            room_area = calculate_area(5, 4)
            doubled_area = room_area * 2

            print(room_area)
            print(doubled_area)
            """),
            md("""
            ## Varsayılan parametre

            Argüman verilmezse varsayılan değer kullanılır.
            """),
            code("""
            def build_message(text, prefix="Bilgi"):
                return f"[{prefix}] {text}"


            print(build_message("Ders başladı"))
            print(build_message("Bir hata oluştu", "Uyarı"))
            """),
            md("""
            ## Fonksiyonu küçük tut

            Bir fonksiyonun adında çok sayıda `ve` kullanıyorsan muhtemelen fazla iş yapıyordur.
            Hesaplama ile kullanıcıdan veri alma/yazdırma davranışlarını ayırmak test etmeyi
            kolaylaştırır.
            """),
            code("""
            def token_cost(token_count, price_per_million):
                return token_count / 1_000_000 * price_per_million


            cost = token_cost(500_000, 2.0)
            print(cost)
            """),
            md("""
            ## Alıştırma

            `calculate_average`, `grade_label` ve `build_student_report` isimli üç küçük fonksiyon
            yaz. Son fonksiyon ilk ikisini kullanarak okunabilir rapor metni döndürsün.
            """),
            finish(
                [
                    "Fonksiyon tanımlayıp çağırabiliyorum.",
                    "Parametre ile argümanı ayırabiliyorum.",
                    "`print` ve `return` farkını örnekle gösterebiliyorum.",
                ],
                "10 — Başlangıç mini projesi",
            ),
        ],
        "10_baslangic_mini_projesi.ipynb": [
            header(
                "10",
                "Mini proje: AI token maliyeti hesaplayıcı",
                "A — Başlangıç kontrol noktası",
                "90–120 dakika",
                "00–09 notebook'ları",
                [
                    "Bir problemi girdi–işlem–çıktı olarak parçalamak",
                    "Fonksiyon, koşul ve veri yapılarını birlikte kullanmak",
                    "Normal ve sınır değerleri denemek",
                    "Çalışan kodu küçük adımlarla geliştirmek",
                ],
            ),
            md("""
            ## Gereksinim

            Program input/output token miktarı ve milyon token başına fiyatları alarak ayrı
            maliyetleri ve toplamı hesaplayacak. Negatif değerleri kabul etmeyecek.

            Önce notebook'ta sabit değerlerle kur. Daha sonra
            `exercises/python/10_token_maliyet_projesi.py` dosyasında gerçek `input` ekle.
            """),
            md("""
            ## 1. Adım — Tek maliyet fonksiyonu

            Aşağıdaki hücreyi çalıştırmadan önce sonucu hesap makinesi kullanmadan tahmin et.
            """),
            code("""
            def calculate_cost(token_count, price_per_million):
                return token_count / 1_000_000 * price_per_million


            example_cost = calculate_cost(500_000, 2.0)
            print(example_cost)
            """),
            md("""
            ## 2. Adım — Toplam maliyet

            Bir fonksiyonun başka fonksiyonu kullanması tekrar eden hesabı azaltır.
            """),
            code("""
            def calculate_total_cost(
                input_tokens,
                output_tokens,
                input_price,
                output_price,
            ):
                input_cost = calculate_cost(input_tokens, input_price)
                output_cost = calculate_cost(output_tokens, output_price)
                return input_cost + output_cost


            total = calculate_total_cost(500_000, 250_000, 2.0, 8.0)
            print(f"Toplam maliyet: ${total:.6f}")
            """),
            md("""
            ## 3. Adım — Geçerlilik kontrolü

            Fonksiyona hata yönetimini henüz eklemiyoruz. Önce çağrıdan önce değerleri koşulla
            kontrol et.
            """),
            code("""
            values = [500_000, 250_000, 2.0, 8.0]
            has_negative_value = False

            for value in values:
                if value < 0:
                    has_negative_value = True

            if has_negative_value:
                print("Değerler negatif olamaz")
            else:
                total = calculate_total_cost(500_000, 250_000, 2.0, 8.0)
                print(f"Toplam maliyet: ${total:.6f}")
            """),
            md("""
            ## Test tablosu

            | Durum | Tokenlar | Fiyatlar | Beklenti |
            |---|---|---|---|
            | Normal | 500000 / 250000 | 2 / 8 | 3.0 |
            | Sıfır | 0 / 0 | 2 / 8 | 0.0 |
            | Negatif | -1 / 0 | 2 / 8 | reddedilmeli |
            | Büyük | 10000000 / 5000000 | 2 / 8 | doğru hesaplanmalı |

            Bunların her birini ayrı çağrıyla dene.
            """),
            finish(
                [
                    "Projeyi küçük adımlara ayırdım.",
                    "Hesaplama fonksiyonlarını kendim yazdım.",
                    "En az dört farklı test durumu denedim.",
                    "Kodun her bölümünü kendi cümlelerimle açıklayabiliyorum.",
                ],
                "11 — Hatalar ve debugging",
            ),
        ],
        "11_hatalar_ve_debugging.ipynb": [
            header(
                "11",
                "Hatalar ve debugging",
                "B — Python'u derinleştirme",
                "75 dakika",
                "Başlangıç mini projesi",
                [
                    "Yaygın hata türlerini tanımak",
                    "Hata mesajını sistematik okumak",
                    "`try` ve `except` ile beklenen hatayı yönetmek",
                    "Sorunu küçük bir örneğe indirgemek",
                ],
            ),
            md("""
            ## Hata türleri

            - `SyntaxError`: Kod Python dilbilgisine uymuyor.
            - `NameError`: Kullanılan isim tanımlı değil.
            - `TypeError`: İşlem veri tipiyle uyumsuz.
            - `ValueError`: Tip uygun fakat değer dönüştürülemiyor/geçersiz.
            - `IndexError` / `KeyError`: Liste indeksi veya dict anahtarı yok.

            Hatalı kodları çalıştırmak yerine önce metin olarak inceleyeceğiz.
            """),
            md("""
            ```python
            print(unknown_name)   # NameError
            print(10 + "5")      # TypeError
            number = int("beş")  # ValueError
            print([1, 2][5])      # IndexError
            ```

            Bir traceback'i aşağıdan yukarı oku: en alt satır hata türü ve mesajdır; üstteki
            satırlar hataya giden çağrı yolunu gösterir.
            """),
            md("""
            ## Beklenen dönüşüm hatasını yönetmek

            Yalnızca gerçekten yönetebildiğin belirli hata türünü yakala.
            """),
            code("""
            raw_values = ["42", "on iki", "7"]

            for raw_value in raw_values:
                try:
                    number = int(raw_value)
                except ValueError:
                    print(f"Geçersiz sayı: {raw_value!r}")
                else:
                    print("Dönüştürüldü:", number)
            """),
            md("""
            ## Kendi hatanı üretmek

            Fonksiyon geçersiz kullanımda `raise` ile açık hata verebilir. Hata sessizce yanlış
            sonuç üretmekten daha güvenlidir.
            """),
            code("""
            def calculate_cost(token_count, price_per_million):
                if token_count < 0 or price_per_million < 0:
                    raise ValueError("Token miktarı ve fiyat negatif olamaz")
                return token_count / 1_000_000 * price_per_million


            try:
                calculate_cost(-1, 2.0)
            except ValueError as error:
                print("Hata yakalandı:", error)
            """),
            md("""
            ## Debugging yöntemi

            1. Beklenen ve gerçek davranışı yaz.
            2. Hatayı tekrar üret.
            3. Hata mesajını tamamen oku.
            4. Girdileri ve tiplerini kontrol et.
            5. Problemi en küçük koda indir.
            6. Tek bir hipotezi dene.
            7. Düzeltmeyi tekrar test et.
            """),
            finish(
                [
                    "En az beş hata türünü ayırabiliyorum.",
                    "Hata mesajını silmeden okuyorum.",
                    "Yalnızca beklediğim exception tipini yakalıyorum.",
                ],
                "12 — İsimler, nesneler ve mutability",
            ),
        ],
        "12_nesneler_ve_mutability.ipynb": [
            header(
                "12",
                "İsimler, nesneler ve mutability",
                "B — Python'u derinleştirme",
                "75–90 dakika",
                "Listeler, dict ve debugging",
                [
                    "Değişkenlerin nesnelere bağlanan isimler olduğunu anlamak",
                    "Mutable ve immutable tipleri ayırmak",
                    "Aliasing davranışını açıklamak",
                    "Gerekli durumda bağımsız kopya üretmek",
                ],
            ),
            md("""
            ## Daha doğru değişken modeli

            Başlangıçta değişkeni değer tutan kutu gibi kullandık. Python'u daha doğru anlamak için
            modeli geliştiriyoruz: **isimler bellekteki nesnelere bağlanır**.
            """),
            code("""
            age = 20
            another_age = age

            print(age)
            print(another_age)
            print(age is another_age)
            """),
            md("""
            ## Immutable değerler

            `int`, `float`, `bool`, `str` ve `tuple` değiştirilemez. Yeni atama eski nesneyi
            değiştirmez; ismi başka nesneye bağlar.
            """),
            code("""
            first = 10
            second = first
            second = 20

            print(first)
            print(second)
            """),
            md("""
            ## Mutable değer ve aliasing

            List, dict ve set yerinde değiştirilebilir. İki isim aynı listeyi gösteriyorsa bir isim
            üzerinden yapılan değişim diğerinden de görünür.
            """),
            code("""
            first = [10, 20]
            second = first
            second.append(30)

            print(first)
            print(second)
            print(first is second)
            """),
            md("""
            ## Bağımsız kopya

            Dış listenin bağımsız olması için `copy` kullanılabilir.
            """),
            code("""
            original = [10, 20]
            independent = original.copy()
            independent.append(30)

            print(original)
            print(independent)
            print(original is independent)
            """),
            md("""
            ## `==` ve `is`

            `==` değerleri, `is` nesne kimliğini karşılaştırır. Değer karşılaştırmasında `==`
            kullan. `is` en sık `value is None` şeklinde kullanılır.
            """),
            code("""
            a = [1, 2]
            b = [1, 2]

            print(a == b)
            print(a is b)

            result = None
            print(result is None)
            """),
            md("""
            ## Alıştırma

            Bir model config dict'i oluştur ve iki farklı isim üzerinden aliasing davranışını
            göster. Ardından `copy` ile bağımsız dış dict üret. Son olarak iç içe liste ekleyip
            shallow copy sınırını gözlemle. Çıktıyı çizerek açıklamaya çalış.
            """),
            finish(
                [
                    "İsim ve nesneyi ayrı kavramlar olarak açıklayabiliyorum.",
                    "Mutable ve immutable tiplere örnek verebiliyorum.",
                    "Aliasing hatasını önceden tahmin edebiliyorum.",
                ],
                "13 — Comprehensions ve iç içe veri",
            ),
        ],
        "13_comprehensions_ve_nested_data.ipynb": [
            header(
                "13",
                "Comprehensions ve iç içe veri",
                "B — Python'u derinleştirme",
                "75 dakika",
                "Döngüler ve veri yapıları",
                [
                    "Liste, dict ve set comprehension yazmak",
                    "Dönüştürme ile filtrelemeyi ayırmak",
                    "İç içe API benzeri veriyi güvenli okumak",
                    "Okunabilirlik için normal döngüyü ne zaman seçmek gerektiğini bilmek",
                ],
            ),
            md("""
            ## Döngüden comprehension'a

            Tek bir açık dönüşümde comprehension kısa ve okunaklıdır.
            """),
            code("""
            numbers = [1, 2, 3, 4, 5]

            squares_with_loop = []
            for number in numbers:
                squares_with_loop.append(number**2)

            squares = [number**2 for number in numbers]

            print(squares_with_loop)
            print(squares)
            """),
            md("""
            ## Filtreleme

            Sondaki `if`, yalnızca koşulu sağlayan elemanları seçer.
            """),
            code("""
            token_counts = [120, 0, 800, -5, 50]
            valid_counts = [count for count in token_counts if count >= 0]

            print(valid_counts)
            """),
            md("""
            ## Dict ve set comprehension
            """),
            code("""
            models = ["small", "medium", "large"]
            name_lengths = {model: len(model) for model in models}
            first_letters = {model[0] for model in models}

            print(name_lengths)
            print(first_letters)
            """),
            md("""
            ## İç içe kayıtlar

            Karmaşık ifadeyi tek satıra sıkıştırma. Önce kayıtları döngüyle oku ve ara isimler
            kullan.
            """),
            code("""
            responses = [
                {"model": "small", "usage": {"input": 100, "output": 20}},
                {"model": "large", "usage": {"input": 250, "output": 60}},
            ]

            totals = []
            for response in responses:
                usage = response["usage"]
                total = usage["input"] + usage["output"]
                totals.append(total)

            print(totals)
            """),
            md("""
            ## Alıştırma

            Öğrenci kayıtlarından notu 70 ve üzeri olanların isimlerini liste comprehension ile
            çıkar. Sonra isim → not dict'i ve benzersiz dersler set'i üret. Aynı işlemi normal
            döngüyle yazıp hangisinin daha okunur olduğunu değerlendir.
            """),
            finish(
                [
                    "Comprehension yapısını soldan sağa okuyabiliyorum.",
                    "Filtre ile dönüşümü ayırabiliyorum.",
                    "Karmaşık durumda normal döngüyü seçiyorum.",
                ],
                "14 — Fonksiyonları derinleştirme",
            ),
        ],
        "14_fonksiyonlari_derinlestirme.ipynb": [
            header(
                "14",
                "Fonksiyonları derinleştirme",
                "B — Python'u derinleştirme",
                "90 dakika",
                "Temel fonksiyonlar ve mutability",
                [
                    "Positional ve keyword argümanları kullanmak",
                    "Keyword-only parametre tasarlamak",
                    "Scope davranışını açıklamak",
                    "Mutable varsayılan tuzağını önlemek",
                    "Saf fonksiyon ile yan etkiyi ayırmak",
                ],
            ),
            md("""
            ## Keyword argümanlar

            Özellikle benzer tipte çok parametre varsa isimle çağırmak okunabilirliği artırır.
            `*` sonrasındaki parametreler yalnızca isimle verilebilir.
            """),
            code("""
            def build_request(prompt, *, model="small", temperature=0.0):
                return {
                    "prompt": prompt,
                    "model": model,
                    "temperature": temperature,
                }


            request = build_request("Özetle", model="large", temperature=0.2)
            print(request)
            """),
            md("""
            ## Local ve global scope

            Fonksiyon içinde oluşturulan isim normalde dışarıda kullanılamaz. Fonksiyonun ihtiyaç
            duyduğu veriyi parametreyle alması global state'e bağlılığı azaltır.
            """),
            code("""
            course_name = "Python"


            def build_title(lesson_name):
                title = f"{course_name}: {lesson_name}"
                return title


            print(build_title("Fonksiyonlar"))
            """),
            md("""
            ## Mutable varsayılan tuzağı

            Aşağıdaki **yanlış** fonksiyonda aynı liste çağrılar arasında paylaşılır.
            """),
            code("""
            def unsafe_add(item, bucket=[]):
                bucket.append(item)
                return bucket


            print(unsafe_add("ilk"))
            print(unsafe_add("ikinci"))
            """),
            md("""
            Doğru yaklaşım `None` kullanıp her gerektiğinde yeni liste oluşturmaktır.
            """),
            code("""
            def safe_add(item, bucket=None):
                if bucket is None:
                    bucket = []
                bucket.append(item)
                return bucket


            print(safe_add("ilk"))
            print(safe_add("ikinci"))
            """),
            md("""
            ## Saf fonksiyon

            Saf fonksiyon aynı girdiye aynı çıktıyı verir ve dış dünyayı değiştirmez. Test etmesi
            kolaydır. Dosya okuma, kullanıcı girdisi ve ekrana yazma gibi yan etkileri mümkün
            olduğunca sistemin sınırında tut.
            """),
            code("""
            def normalize_prompt(prompt):
                return " ".join(prompt.strip().split())


            raw_prompt = "  Python'ı    öğren  "
            print(normalize_prompt(raw_prompt))
            """),
            finish(
                [
                    "Keyword-only parametre yazabiliyorum.",
                    "Local ve global isimleri ayırabiliyorum.",
                    "Mutable varsayılan hatasını tanıyabiliyorum.",
                    "Hesaplama ile I/O davranışını ayırıyorum.",
                ],
                "15 — Dosyalar ve JSON",
            ),
        ],
        "15_dosyalar_ve_json.ipynb": [
            header(
                "15",
                "Dosyalar ve JSON",
                "B — Python'u derinleştirme",
                "90 dakika",
                "Fonksiyonlar ve exception",
                [
                    "`Path` ile dosya yolları oluşturmak",
                    "Metin dosyası okuyup yazmak",
                    "`with` ile kaynakları güvenli yönetmek",
                    "Python verisini JSON'a dönüştürmek",
                ],
            ),
            md("""
            ## Güvenli geçici çalışma alanı

            Ders örnekleri gerçek dosyalarını değiştirmemek için geçici klasör kullanır. Blok
            bittiğinde klasör otomatik temizlenir.
            """),
            code("""
            from pathlib import Path
            from tempfile import TemporaryDirectory

            with TemporaryDirectory() as temp_directory:
                path = Path(temp_directory) / "note.txt"
                path.write_text("Python öğreniyorum", encoding="utf-8")
                content = path.read_text(encoding="utf-8")
                print(content)
            """),
            md("""
            ## `with` ile satır satır okuma

            `with`, hata olsa bile dosyanın kapatılmasını sağlar.
            """),
            code("""
            from pathlib import Path
            from tempfile import TemporaryDirectory

            with TemporaryDirectory() as temp_directory:
                path = Path(temp_directory) / "lessons.txt"
                path.write_text("değişkenler\\nlisteler\\nfonksiyonlar\\n", encoding="utf-8")

                with path.open("r", encoding="utf-8") as file:
                    for line in file:
                        print(line.strip())
            """),
            md("""
            ## JSON

            JSON, uygulamalar arasında veri taşımak için kullanılan metin formatıdır. Dict/list
            yapılarıyla doğal biçimde eşleşir.
            """),
            code("""
            import json

            config = {
                "model": "small",
                "temperature": 0.2,
                "active": True,
            }

            json_text = json.dumps(config, ensure_ascii=False, indent=2)
            restored = json.loads(json_text)

            print(json_text)
            print(restored["model"])
            """),
            md("""
            ## JSON dosyası
            """),
            code("""
            import json
            from pathlib import Path
            from tempfile import TemporaryDirectory

            records = [
                {"model": "small", "tokens": 120},
                {"model": "large", "tokens": 300},
            ]

            with TemporaryDirectory() as temp_directory:
                path = Path(temp_directory) / "usage.json"
                path.write_text(
                    json.dumps(records, ensure_ascii=False, indent=2),
                    encoding="utf-8",
                )
                loaded_records = json.loads(path.read_text(encoding="utf-8"))
                print(loaded_records)
            """),
            md("""
            ## Alıştırma

            `exercises/python/15_calisma_kaydi.py` dosyasında çalışma kaydını JSON'a yazan ve tekrar
            okuyup toplam süreyi hesaplayan programı tamamla. Dosya yok ve JSON bozuk durumlarını
            ayrı ele al.
            """),
            finish(
                [
                    "Path ile dosya yolu kurabiliyorum.",
                    "Encoding'i açıkça belirtiyorum.",
                    "Python verisini JSON metnine ve geri dönüştürebiliyorum.",
                ],
                "16 — Modüller, paketler ve sanal ortam",
            ),
        ],
        "16_moduller_paketler_venv.ipynb": [
            header(
                "16",
                "Modüller, paketler ve sanal ortam",
                "B — Python'u derinleştirme",
                "60–75 dakika",
                "Fonksiyonlar ve dosyalar",
                [
                    "Modül ve paket kavramlarını ayırmak",
                    "Import ifadelerini okumak",
                    "`__name__ == '__main__'` yapısını anlamak",
                    "Sanal ortamın neden gerekli olduğunu açıklamak",
                ],
            ),
            md("""
            ## Modül ve import

            Bir `.py` dosyası modüldür. Başka dosyadaki hazır davranışı import ederek
            kullanabiliriz. Standart kütüphane Python ile birlikte gelir.
            """),
            code("""
            import statistics
            from pathlib import Path

            scores = [70, 80, 90]
            print(statistics.mean(scores))
            print(Path.cwd())
            """),
            md("""
            ## Paket düzeni

            Bu projede tekrar kullanılabilir kod `src/ai_roadmap/` altında, testler `tests/`
            altında bulunur:

            ```text
            src/
              ai_roadmap/
                __init__.py
                token_cost.py
            tests/
              test_token_cost.py
            ```
            """),
            md("""
            ## Bir dosyanın doğrudan çalışması

            Aşağıdaki yapı, fonksiyonları import edilebilir tutarken komut satırı davranışını
            ayırır:

            ```python
            def main():
                print("Program başladı")

            if __name__ == "__main__":
                main()
            ```
            """),
            md("""
            ## Sanal ortam

            `.venv`, bu projenin Python ve üçüncü taraf paketlerini diğer projelerden ayırır.
            Şu anda seçili doğru interpreter:

            ```text
            C:\\Users\\yagod\\Desktop\\python\\.venv\\Scripts\\python.exe
            ```

            Paket komutlarında `python -m ...` biçimi, işlemin seçili Python ile yapılmasını sağlar.
            """),
            code("""
            import sys

            print(sys.executable)
            print(sys.version.split()[0])
            """),
            md("""
            ## Alıştırma

            `src/ai_roadmap/text_tools.py` modülü oluştur. İçine `normalize_prompt` ve
            `count_words` fonksiyonlarını taşı. `__init__.py` üzerinden import et ve küçük bir
            `.py` dosyasından çağır.
            """),
            finish(
                [
                    "Modül ile paketi ayırabiliyorum.",
                    "Import sırasında kod çalışmasının neden riskli olabileceğini biliyorum.",
                    "Notebook kernel yolunun `.venv` içerdiğini kontrol edebiliyorum.",
                ],
                "17 — OOP ve dataclass",
            ),
        ],
        "17_oop_ve_dataclass.ipynb": [
            header(
                "17",
                "OOP ve dataclass",
                "B — Python'u derinleştirme",
                "90 dakika",
                "Fonksiyonlar, mutability ve modüller",
                [
                    "Sınıf ve instance kavramlarını ayırmak",
                    "State ile davranışı bir araya getirmek",
                    "Invariant doğrulaması yapmak",
                    "Veri sınıflarında `dataclass` kullanmak",
                    "Her şeyi sınıfa dönüştürmemek",
                ],
            ),
            md("""
            ## İlk sınıf

            Sınıf yeni bir tip tarif eder; instance bu tipten oluşturulan nesnedir. `self`, çalışan
            instance'ı gösterir.
            """),
            code("""
            class StudySession:
                def __init__(self, topic, minutes):
                    self.topic = topic
                    self.minutes = minutes

                def describe(self):
                    return f"{self.topic}: {self.minutes} dakika"


            session = StudySession("Python", 45)
            print(session.describe())
            """),
            md("""
            ## Geçerli state'i korumak

            Nesne oluşturulurken kuralları kontrol etmek, sistemin geri kalanında geçersiz değerle
            karşılaşma ihtimalini azaltır.
            """),
            code("""
            class UsageRecord:
                def __init__(self, model, input_tokens, output_tokens):
                    if not model.strip():
                        raise ValueError("Model adı boş olamaz")
                    if input_tokens < 0 or output_tokens < 0:
                        raise ValueError("Token miktarı negatif olamaz")

                    self.model = model
                    self.input_tokens = input_tokens
                    self.output_tokens = output_tokens

                def total_tokens(self):
                    return self.input_tokens + self.output_tokens


            record = UsageRecord("small", 120, 30)
            print(record.total_tokens())
            """),
            md("""
            ## Dataclass

            Veri ağırlıklı sınıflarda `dataclass`, tekrar eden başlangıç ve gösterim kodunu üretir.
            """),
            code("""
            from dataclasses import dataclass


            @dataclass
            class ModelConfig:
                name: str
                temperature: float = 0.0
                max_tokens: int = 512

                def __post_init__(self):
                    if not 0 <= self.temperature <= 2:
                        raise ValueError("temperature 0–2 aralığında olmalıdır")


            config = ModelConfig("small", temperature=0.2)
            print(config)
            """),
            md("""
            ## Mutable alanlarda `default_factory`
            """),
            code("""
            from dataclasses import dataclass, field


            @dataclass
            class Conversation:
                messages: list[str] = field(default_factory=list)

                def add_message(self, message):
                    self.messages.append(message)


            first = Conversation()
            second = Conversation()
            first.add_message("Merhaba")

            print(first.messages)
            print(second.messages)
            """),
            md("""
            ## Ne zaman sınıf?

            Birlikte korunması gereken state ve davranış varsa sınıf faydalıdır. Yalnızca girdiyi
            sonuca dönüştüren küçük bir işlemde fonksiyon çoğunlukla daha basittir.
            """),
            finish(
                [
                    "Sınıf ile instance arasındaki farkı açıklayabiliyorum.",
                    "`self` kullanımını okuyabiliyorum.",
                    "Mutable dataclass alanında `default_factory` kullanıyorum.",
                    "Fonksiyonun daha basit olduğu durumları görebiliyorum.",
                ],
                "18 — Iterator ve generator",
            ),
        ],
        "18_iterator_ve_generator.ipynb": [
            header(
                "18",
                "Iterator ve generator",
                "B — Python'u derinleştirme",
                "75–90 dakika",
                "Döngüler ve fonksiyonlar",
                [
                    "Iterable ve iterator farkını anlamak",
                    "`iter` ve `next` mekanizmasını gözlemlemek",
                    "`yield` ile lazy değer üretmek",
                    "Büyük veri akışlarını batch'lere ayırmak",
                ],
            ),
            md("""
            ## Döngünün altında ne var?

            `for`, iterable nesneden iterator alır ve sıradaki değerleri ister. Iterator bittiğinde
            `StopIteration` oluşur; `for` bunu kendisi yönetir.
            """),
            code("""
            values = [10, 20, 30]
            iterator = iter(values)

            print(next(iterator))
            print(next(iterator))
            print(next(iterator))

            try:
                next(iterator)
            except StopIteration:
                print("Akış tamamlandı")
            """),
            md("""
            ## Generator

            `yield`, bütün sonuçları aynı anda listeye koymak yerine ihtiyaç oldukça üretir.
            """),
            code("""
            def count_up_to(limit):
                number = 1
                while number <= limit:
                    yield number
                    number = number + 1


            numbers = count_up_to(3)
            print(next(numbers))
            print(next(numbers))
            print(next(numbers))
            """),
            md("""
            ## Batch generator
            """),
            code("""
            def batches(items, size):
                if size <= 0:
                    raise ValueError("size pozitif olmalıdır")

                for start in range(0, len(items), size):
                    yield items[start : start + size]


            for batch in batches([1, 2, 3, 4, 5], 2):
                print(batch)
            """),
            md("""
            ## Generator expression

            Liste comprehension köşeli parantezle bütün sonuçları üretir. Generator expression
            normal parantezle lazy akış üretir ve tüketildikten sonra boş kalır.
            """),
            code("""
            squares = (number**2 for number in range(5))

            print(list(squares))
            print(list(squares))
            """),
            md("""
            ## Alıştırma

            `exercises/python/18_lazy_batches.py` içinde herhangi bir iterable'ı N elemanlı
            batch'lere ayıran generator yaz. Tüm girdiyi baştan listeye çevirmemeli.
            """),
            finish(
                [
                    "Iterable ile iterator arasındaki farkı biliyorum.",
                    "Generator'ın neden bellek dostu olduğunu açıklayabiliyorum.",
                    "Bir generator'ın tek kullanımlı olabileceğini biliyorum.",
                ],
                "19 — Type hints, test ve logging",
            ),
        ],
        "19_typing_test_logging.ipynb": [
            header(
                "19",
                "Type hints, test ve logging",
                "C — Profesyonel Python",
                "90–120 dakika",
                "A ve B bölümleri",
                [
                    "Type hint ile fonksiyon sözleşmesi anlatmak",
                    "Normal, sınır ve hata testi yazmak",
                    "Arrange–Act–Assert düzenini kullanmak",
                    "`print` ile logging kullanımını ayırmak",
                    "Kalite araçlarını çalıştırmak",
                ],
            ),
            md("""
            ## Type hints

            Type hint kodu otomatik doğrulamaz; insana, editöre ve mypy aracına beklenen tipleri
            anlatır. Dışarıdan gelen veri yine çalışma zamanında doğrulanmalıdır.
            """),
            code("""
            def calculate_cost(token_count: int, price_per_million: float) -> float:
                if token_count < 0 or price_per_million < 0:
                    raise ValueError("Değerler negatif olamaz")
                return token_count / 1_000_000 * price_per_million


            print(calculate_cost(500_000, 2.0))
            print(calculate_cost.__annotations__)
            """),
            md("""
            ## Basit test ve AAA

            Arrange veriyi hazırlar, Act davranışı çalıştırır, Assert sonucu doğrular.
            """),
            code("""
            # Arrange
            token_count = 500_000
            price = 2.0

            # Act
            result = calculate_cost(token_count, price)

            # Assert
            assert result == 1.0
            assert calculate_cost(0, 2.0) == 0.0
            print("Normal ve sınır testleri geçti")
            """),
            md("""
            ## Hata testi
            """),
            code("""
            try:
                calculate_cost(-1, 2.0)
            except ValueError as error:
                assert "negatif" in str(error)
                print("Hata testi geçti")
            else:
                raise AssertionError("ValueError bekleniyordu")
            """),
            md("""
            ## pytest

            Gerçek projede testler `tests/` altında bulunur. Terminalde:

            ```powershell
            .\\.venv\\Scripts\\python.exe -m pytest
            ```

            Test adı davranışı açıklamalıdır:
            `test_calculate_cost_rejects_negative_token_count` gibi.
            """),
            md("""
            ## Logging

            Uygulama/kütüphane kodunda `logging`, seviye ve hedefin sonradan yapılandırılmasını
            sağlar. Secret, parola veya hassas prompt içeriğini loglama.
            """),
            code("""
            import logging

            logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
            logger = logging.getLogger("ai_roadmap")

            logger.info("Hesaplama tamamlandı model=%s tokens=%d", "small", 500_000)
            """),
            md("""
            ## Kalite komutları

            ```powershell
            .\\.venv\\Scripts\\python.exe -m pytest
            .\\.venv\\Scripts\\python.exe -m ruff check .
            .\\.venv\\Scripts\\python.exe -m mypy
            ```

            Araç uyarısını yalnızca susturma; önce hangi riski anlattığını öğren.
            """),
            finish(
                [
                    "Basit type hint yazıp okuyabiliyorum.",
                    "Normal, sınır ve hata testi yazıyorum.",
                    "Test adıyla davranışı anlatıyorum.",
                    "Logging'e hassas veri koymuyorum.",
                ],
                "20 — Python bitirme projesi",
            ),
        ],
        "20_python_bitirme_projesi.ipynb": [
            header(
                "20",
                "Python bitirme projesi: AI kullanım analizcisi",
                "C — Aşama 1 bitirme projesi",
                "1–2 hafta",
                "00–19 notebook'ları",
                [
                    "Problemi modüllere ve küçük fonksiyonlara ayırmak",
                    "JSONL kayıtlarını satır satır okumak",
                    "Veriyi doğrulayıp model bazında raporlamak",
                    "Test, type hint ve logging kullanmak",
                    "Çalıştırılabilir bir komut satırı uygulaması üretmek",
                ],
            ),
            md("""
            ## Senaryo

            Her satırında bir model çağrısı bulunan JSONL dosyasını işleyeceksin:

            ```json
            {"model":"small","input_tokens":120,"output_tokens":30,"latency_ms":245,"ok":true}
            ```

            Uygulama kayıtları doğrulayacak, model bazında özet oluşturacak ve JSON raporu yazacak.
            """),
            md("""
            ## Projeyi beş küçük sürümde geliştir

            1. **Sürüm 1:** Sabit listeden toplam token hesapla.
            2. **Sürüm 2:** JSONL dosyasından kayıtları oku.
            3. **Sürüm 3:** Geçersiz kayıtları açık hatayla reddet.
            4. **Sürüm 4:** Model bazında maliyet, başarı oranı ve latency raporla.
            5. **Sürüm 5:** CLI, test, type hint, logging ve README ekle.

            Her sürüm çalışmadan bir sonrakine geçme.
            """),
            md("""
            ## Önerilen proje yapısı

            ```text
            projects/usage_analyzer/
              README.md
              usage_analyzer/
                __init__.py
                models.py
                readers.py
                pricing.py
                report.py
                cli.py
              tests/
                test_models.py
                test_readers.py
                test_pricing.py
                test_report.py
            ```
            """),
            md("""
            ## Zorunlu rapor alanları

            Her model için:

            - İstek, başarılı istek ve hatalı istek sayısı
            - Input, output ve toplam token
            - Başarı oranı
            - Toplam maliyet
            - Ortalama latency

            Ayrıca bütün modeller için genel toplam üret.
            """),
            md("""
            ## Test matrisi

            | Bölüm | Normal | Sınır | Hata |
            |---|---|---|---|
            | Kayıt | geçerli değerler | sıfır token | negatif/eksik/yanlış tip |
            | Dosya | çok satır | boş dosya | bozuk JSON |
            | Fiyat | bilinen model | sıfır kullanım | bilinmeyen model |
            | Rapor | çok model | tek kayıt | geçersiz veri |

            Testi kod bittikten sonra değil, her küçük davranışla birlikte yaz.
            """),
            code("""
            # İlk prototip: yalnızca veri biçimini tanımak için.
            sample_records = [
                {
                    "model": "small",
                    "input_tokens": 120,
                    "output_tokens": 30,
                    "latency_ms": 245,
                    "ok": True,
                },
                {
                    "model": "large",
                    "input_tokens": 250,
                    "output_tokens": 60,
                    "latency_ms": 510,
                    "ok": True,
                },
            ]

            total_tokens = 0
            for record in sample_records:
                total_tokens += record["input_tokens"] + record["output_tokens"]

            print("İlk prototip toplamı:", total_tokens)
            """),
            md("""
            ## Aşama 1 mezuniyet ölçütü

            - [ ] Proje temiz `.venv` ortamında çalışıyor.
            - [ ] `pytest`, Ruff ve mypy başarılı.
            - [ ] Hata mesajlarında dosya ve satır bağlamı bulunuyor.
            - [ ] Büyük dosya tamamen belleğe alınmadan işleniyor.
            - [ ] İş mantığı kullanıcı girdisi ve `print`ten ayrılmış.
            - [ ] README kurulum, kullanım, veri biçimi ve tasarım kararlarını açıklıyor.
            - [ ] Kodu notebook'a bakmadan anlatabiliyorum.

            Bunların tamamı karşılandığında Aşama 2 — Veri ve Matematik başlayacak.
            """),
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--force",
        action="store_true",
        help="Mevcut notebook'ların üzerine yaz (öğrenci cevaplarını silebilir).",
    )
    args = parser.parse_args()

    NOTEBOOK_DIR.mkdir(parents=True, exist_ok=True)
    lessons = build_lessons()
    for filename, cells in lessons.items():
        write_notebook(filename, cells, force=args.force)

    print(f"{len(lessons)} notebook üretildi: {NOTEBOOK_DIR}")


if __name__ == "__main__":
    main()
