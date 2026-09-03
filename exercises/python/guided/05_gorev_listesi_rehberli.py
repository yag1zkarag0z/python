"""Ders 05 — Liste işlemleri için rehberli görev yöneticisi."""

# -----------------------------------------------------------------------------
# BÖLÜM A — ÇÖZÜLMÜŞ ÖRNEK: Alışveriş listesi
# -----------------------------------------------------------------------------
print("=== Çözülmüş örnek: Alışveriş listesi ===")

shopping = ["ekmek", "süt", "yumurta"]
print("Başlangıç:", shopping)

shopping.append("kahve")          # Sona tek eleman ekler.
shopping[1] = "badem sütü"        # İndeks 1, ikinci elemandır.
shopping.insert(0, "meyve")       # İlk konuma ekler.
bought_item = shopping.pop(2)      # Üçüncü elemanı çıkarıp döndürür.

print("Alınan:", bought_item)
print("Kalan:", shopping)
assert shopping == ["meyve", "ekmek", "yumurta", "kahve"]

# -----------------------------------------------------------------------------
# BÖLÜM B — ANA GÖREV: Çalışma görevleri
# -----------------------------------------------------------------------------
print("\n=== Ana görev: Çalışma görevleri ===")

# TODO 1: En az dört anlamlı çalışma görevi oluştur.
tasks = ["notebook oku", "örnek yaz", "alıştırma çöz", "tekrar et"]
print("1. Başlangıç:", tasks)

# TODO 2: Sona yeni görev ekle ve sonucu yazdır.
# TODO 3: İkinci görevi daha açıklayıcı metinle değiştir ve yazdır.
# TODO 4: İlk görevi pop(0) ile çıkarıp completed_task isminde sakla.
# TODO 5: Kalanları, tamamlananı, görev sayısını ve son görevi yazdır.

# Kendi çözümünü aşağıya yaz.

# KONTROL
# [ ] append ile tek değer ekledim.
# [ ] İndekslerin 0'dan başladığını hesaba kattım.
# [ ] pop sonucunu kaybetmeden değişkende tuttum.
# [ ] Her işlemden önce listenin yeni hâlini tahmin ettim.
