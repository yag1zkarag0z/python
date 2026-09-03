"""Ders 06: Not doğrulama ve değerlendirme.

Kullanıcıdan 0–100 arasında not al. Aralık dışını reddet. Geçerli notlarda 0–49 Başarısız,
50–69 Geçer, 70–84 İyi, 85–100 Çok iyi etiketi üret.
"""

score_text = input("Not: ")
score = int(score_text)

# TODO: Önce geçerlilik, sonra başarı aralığı kontrollerini yaz.

if 0<score and score<=49:
    result = "Başarısız";
elif 50<= score and score<69:
     result = "Geçer";
elif 70<score and score <= 84:
     result = "İyi";
elif 85<= score and score <= 100:
     result = "Başarılı";  

print(result);

