score_text = input("Not: ")
score = int(score_text)

# TODO: Önce geçerlilik, sonra başarı aralığı kontrollerini yaz.

if 0<score and score<100:
     False
elif 0<score and score<=49:
    print("Başarısız");
elif 50<= score and score<69:
     print("Geçer");
elif 70<score and score <= 84:
     print("İyi");
elif 85<= score and score <= 100:
     print("Başarılı");  