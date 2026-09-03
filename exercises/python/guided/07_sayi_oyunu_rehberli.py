"""Ders 07 — while döngüsü ve state için rehberli sayı oyunu."""

# -----------------------------------------------------------------------------
# BÖLÜM A — ÇÖZÜLMÜŞ ÖRNEK: Şifreyi bulana kadar dene (simülasyon)
# -----------------------------------------------------------------------------
print("=== Çözülmüş örnek: Deneme akışı ===")

secret_code = 7
simulated_guesses = [3, 9, 7]
attempt_count = 0

for guess in simulated_guesses:
    attempt_count = attempt_count + 1
    if guess < secret_code:
        print(guess, "-> Daha büyük")
    elif guess > secret_code:
        print(guess, "-> Daha küçük")
    else:
        print(guess, "-> Doğru")
        break

print("Deneme:", attempt_count)
assert attempt_count == 3

# Mantık: Her turda girdi -> sayaç artışı -> küçük/büyük/doğru kararı bulunur.
# Doğru tahminde break sonraki değerlerin işlenmesini engeller.

# -----------------------------------------------------------------------------
# BÖLÜM B — ANA GÖREV: Etkileşimli sayı tahmini
# -----------------------------------------------------------------------------
print("\n=== Ana görev: Sayı tahmini ===")

target = 17
attempt_count = 0

# TODO 1: guess için target'tan farklı bir başlangıç değeri seç.
# TODO 2: guess != target olduğu sürece çalışan while yaz.
# TODO 3: Döngü içinde input alıp int'e çevir.
# TODO 4: Her gerçek tahminden sonra attempt_count değerini 1 artır.
# TODO 5: Küçükte "Daha büyük", büyükte "Daha küçük" yazdır.
# TODO 6: Döngü bittikten sonra doğru mesajı ve deneme sayısını yazdır.

# İskelet (yorumları sırayla gerçek koda dönüştür):
# guess = 0
# while guess != target:
#     guess = int(input("Tahmin: "))
#     ...

# TEST PLANI
# 1. İlk seferde 17 -> deneme 1.
# 2. 10, 20, 17 -> iki yön mesajı ve deneme 3.
# 3. Aynı yanlış tahmini iki kez -> sayaç iki kez artmalı.
