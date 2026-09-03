"""Ders 12 — Aliasing, shallow copy ve nested mutability için rehberli deney."""

from copy import deepcopy

# -----------------------------------------------------------------------------
# BÖLÜM A — ÇÖZÜLMÜŞ ÖRNEK: İç içe öğrenci profili
# -----------------------------------------------------------------------------
print("=== Çözülmüş örnek: Kopyalama katmanları ===")

profile = {"name": "Ada", "skills": ["python"]}
alias = profile
shallow = profile.copy()
deep = deepcopy(profile)

alias["name"] = "Ada L."
shallow["skills"].append("sql")
deep["skills"].append("git")

print("Orijinal:", profile)
print("Alias:", alias)
print("Shallow:", shallow)
print("Deep:", deep)
print("Dış nesneler:", profile is alias, profile is shallow, profile is deep)
print("İç listeler:", profile["skills"] is shallow["skills"], profile["skills"] is deep["skills"])

# -----------------------------------------------------------------------------
# BÖLÜM B — ANA GÖREV: Model config deneyi
# -----------------------------------------------------------------------------
print("\n=== Ana görev: Model config kopyaları ===")

original_config = {"model": "small", "layers": [64, 32]}

# TODO 1: config_alias = original_config oluştur.
# TODO 2: Alias üzerinden model adını değiştir; iki dict'i ve `is` sonucunu yazdır.
# TODO 3: shallow_copy = original_config.copy() oluştur.
# TODO 4: Shallow copy'nin model alanını değiştir; dış dict'in bağımsızlığını gözlemle.
# TODO 5: Shallow copy'nin layers listesine 16 ekle; orijinalin neden değiştiğini açıkla.
# TODO 6: deepcopy ile deneyip iç listenin bağımsız olduğunu göster.

# Her değişiklikten ÖNCE tahminini yorum olarak yaz.
# Sonuçları yalnızca == ile değil, dış ve iç nesnelerde is ile de karşılaştır.
