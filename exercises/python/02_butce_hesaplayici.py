"""Ders 02: Aylık öğrenme bütçesi hesaplayıcı.

Kurs, kitap ve araç giderlerini topla. Aylık bütçeden çıkar ve kullanılan bütçe yüzdesini hesapla.
Her ara sonucu anlamlı bir değişkende tut.
"""

monthly_budget = 2_000.0
course_cost = 450.0
book_cost = 300.0
tool_cost = 150.0

# TODO: total_cost, remaining_budget ve used_percent değerlerini hesapla ve yazdır.

total_cost = book_cost + tool_cost + course_cost
remaining_budget = monthly_budget - total_cost
# Düzeltme: kullanılan oran, harcanan tutarın bütçeye oranıdır (%45).
# Önceki çözüm notes/arsiv içindeki değişim öncesi kopyada korunuyor.
used_percent = (total_cost / monthly_budget) * 100

print(total_cost)
print(remaining_budget)
print(used_percent)
