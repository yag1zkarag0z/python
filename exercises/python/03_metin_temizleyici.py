"""Ders 03: Kullanıcı tarafından yazılmış model adını temizle.

Baş/son boşlukları kaldır, küçük harfe dönüştür, iç boşlukları tireyle değiştir ve temiz adla
okunabilir bir f-string mesajı üret.
"""

raw_model_name = "  My Example Model  "

# TODO: cleaned_model_name oluştur ve sonucu yazdır.

cleaned_model_name = raw_model_name.strip().lower().replace(" ", "-");
print(cleaned_model_name);