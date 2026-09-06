"""Ders 06: Not doğrulama ve değerlendirme.

Kullanıcıdan 0–100 arasında not al. Aralık dışını reddet. Geçerli notlarda 0–49 Başarısız,
50–69 Geçer, 70–84 İyi, 85–100 Çok iyi etiketi üret.
"""

score_text = input("Not: ")
score = int(score_text)

# TODO: Önce geçerlilik, sonra başarı aralığı kontrollerini yaz.

# Düzeltme: önce geçerlilik, sonra dahil olan alt sınırlar.
# Önceki deneme notes/arsiv kopyasında; bağımsız tekrar 06 çalışma kâğıdı içinde.
if score < 0 or score > 100:
    result = "Geçersiz"
elif score >= 85:
    result = "Çok iyi"
elif score >= 70:
    result = "İyi"
elif score >= 50:
    result = "Geçer"
else:
    result = "Başarısız"

print(result)
