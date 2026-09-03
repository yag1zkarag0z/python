# 07 — Döngüler Çalışma Kağıdı Cevap Anahtarı

Bu dosyayı ancak çalışma kağıdındaki soruları kendin denedikten sonra aç. Kodun farklı ama aynı
sonucu doğru biçimde üretiyorsa çözümün yine doğru olabilir.

## 1. Isınma

Çıktı dört satırdır:

```text
kod 3
veri 4
model 5
Döngü sonrası: model
```

Döngü bittikten sonra `word`, son bağlanan değer olan `"model"` değerini tutar.

### Alıştırma 1

```python
study_minutes = [25, 40, 15, 60, 30]

total_minutes = 0
long_session_count = 0

for minutes in study_minutes:
    total_minutes = total_minutes + minutes
    if minutes >= 30:
        long_session_count = long_session_count + 1

print("Toplam dakika:", total_minutes)
print("Uzun oturum sayısı:", long_session_count)
```

## 2. `range`

- A: `3 4 5 6 7`
- B: `10 8 6 4`
- C: Hiç sayı üretmez; yalnızca `<- C bitti` görünür.

### Alıştırma 2

```python
for number in range(20, 0, -4):
    print(number, end=" ")
```

### Alıştırma 3

```python
square_total = 0

for number in range(1, 11):
    square_total = square_total + number**2

print("Kareler toplamı:", square_total)
```

## 3. `enumerate`

### Alıştırma 4

```python
tasks = ["Notebook'u bitir", "Alıştırmayı çöz", "Ertesi gün tekrar et"]

for position, task in enumerate(tasks, start=1):
    print(f"{position}. {task}")
```

### Alıştırma 5

```python
results = ["başarılı", "başarılı", "hata", "başarılı", "hata"]

for position, result in enumerate(results, start=1):
    if result == "hata":
        print(f"İlk hata {position}. sırada")
        break
```

## 4. `continue` ve `break`

Tahmin sorusunun çıktısı `8`, `12` ve `0` olur. `-3`, `continue` nedeniyle atlanır. `20`
görüldüğünde `break` çalışır; `20` ve sonraki `5` yazdırılmaz.

### Alıştırma 6

```python
scores = [80, -1, 70, 75, 999, 100]
valid_total = 0
valid_count = 0

for score in scores:
    if score < 0:
        continue
    if score == 999:
        break
    valid_total = valid_total + score
    valid_count = valid_count + 1

print("Geçerli toplam:", valid_total)
print("Geçerli kayıt sayısı:", valid_count)
```

## 5. `while`

### Alıştırma 7

```python
countdown = 5

while countdown > 0:
    print(countdown)
    countdown = countdown - 1

print("Başla!")
```

- Başlangıç değeri: `5`
- Devam koşulu: `countdown > 0`
- İlerleme adımı: `countdown = countdown - 1`

### Alıştırma 8

```python
choice = 0

while choice < 1 or choice > 5:
    choice = int(input("1 ile 5 arasında seçim: "))

print("Seçimin:", choice)
```

## 6. Hata avı

### Hata A

`range` bitiş değerini dahil etmez. Bu nedenle bitiş `11` olmalıdır.

```python
for number in range(1, 11):
    print(number)
```

### Hata B

`energy` döngü içinde değişmediği için koşul hep doğru kalır.

```python
energy = 3
while energy > 0:
    print(energy)
    energy = energy - 1
```

### Hata C

`break`, `if` bloğunun dışında olduğu için ilk turda puanın geçip geçmediğine bakılmadan döngü
biter. `break` bir geçen puan bulunduğunda çalışmalıdır.

```python
for score in [40, 55, 90]:
    if score >= 50:
        print("İlk geçen puan:", score)
        break
```

## 7. Karışık pratik

### Alıştırma 9

```python
numbers = [3, 8, 5, 12, 1, 4, 10]
even_total = 0
odd_total = 0

for number in numbers:
    if number % 2 == 0:
        even_total = even_total + number
    else:
        odd_total = odd_total + number

print("Çift toplamı:", even_total)
print("Tek toplamı:", odd_total)
```

### Alıştırma 10

```python
temperatures = [18, 24, 21, 31, 27, 19]
largest = temperatures[0]

for temperature in temperatures:
    if temperature > largest:
        largest = temperature

print("En yüksek sıcaklık:", largest)
```

### Alıştırma 11

```python
for number in range(1, 31):
    if number % 3 == 0 and number % 5 == 0:
        print("Python AI")
    elif number % 3 == 0:
        print("Python")
    elif number % 5 == 0:
        print("AI")
    else:
        print(number)
```

İki sayıya birden bölünme koşulu önce yazılır. Önce yalnızca `% 3 == 0` kontrol edilseydi `15`
için hemen `Python` dalına girilir, `Python AI` dalına hiç ulaşılamazdı.

## 8. Mini proje

```python
sessions = []

while True:
    print("1 - Dakika ekle")
    print("2 - Özet göster")
    print("q - Çıkış")
    choice = input("Seçim: ")

    if choice == "1":
        minutes = int(input("Dakika: "))
        if minutes < 1:
            print("Geçersiz süre")
        else:
            sessions.append(minutes)
            print("Oturum eklendi")
    elif choice == "2":
        total = 0
        for minutes in sessions:
            total = total + minutes
        print("Oturum sayısı:", len(sessions))
        print("Toplam dakika:", total)
    elif choice == "q":
        break
    else:
        print("Geçersiz seçim")

print("Program kapandı")
```

## 9. Çıkış bileti — Örnek cevaplar

1. Yalnızca değerlere ihtiyaç varsa doğrudan dolaşmak daha sade ve indeks hatalarına daha az
   açıktır.
2. `2, 4, 6, 8` üretir. `range` bitiş değerini dahil etmez.
3. `continue` mevcut turu atlayıp sonraki tura geçer; `break` bütün döngüyü bitirir.
4. Koşulu etkileyen değerin her turda sona doğru ilerlediğini kontrol ederim. Gerekirse küçük
   değerlerle adım adım izlerim.
5. Döngünün bütün turlarında aynı toplamı güncellemek gerekir. İçeride oluşturulursa her turda
   sıfırlanır.
