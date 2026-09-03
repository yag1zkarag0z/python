"""Ders 05: Çalışma görevleri listesi.

En az dört görevden oluşan liste oluştur. Yeni görev ekle, ikinci görevi değiştir, tamamlanan ilk
görevi çıkar ve hem kalan görevleri hem tamamlanan görevi yazdır.
"""

# TODO: Liste işlemlerini sırayla tamamla. Her adımdan sonra çıktıyı tahmin et.

tasks = ["oyna", "yap", "çek", "git"]
print("Başlangıç:", tasks)

# Yeni görev ekle
tasks.append("kaldır")
print("Eklemeden sonra:", tasks)

# İkinci görevi değiştir
tasks[1] = "geç"
print("Değişiklikten sonra:", tasks)

# İlk görevi çıkar ve sakla
completed_task = tasks.pop(0)

print("Tamamlanan görev:", completed_task)
print("Kalan görevler:", tasks)
