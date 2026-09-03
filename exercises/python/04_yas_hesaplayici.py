"""Ders 04: Kullanıcı girdisiyle yaş hesaplayıcı.

Kullanıcıdan adını ve yaşını al. Yaşı tam sayıya dönüştür. Gelecek yıl ve beş yıl sonraki yaşını
f-string ile yazdır.
"""

# TODO: input, int dönüşümü, hesaplama ve çıktı adımlarını sırayla yaz.

kullanıcı_adı = input("Adın?");
ad = str(kullanıcı_adı);

yas_a = input("Yas?");
yas = int(yas_a);
print(f"Yas:{yas} Ad:{ad}");