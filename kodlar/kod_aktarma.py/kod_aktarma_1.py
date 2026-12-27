yas=int(input("Yaşınızı giriniz:"))
sepet=float(input("Sepet tutarını giriniz:"))
kupon=input("Kupon aktif mi? (evet/hayır):")
if kupon == "evet" and (yas >= 18 or sepet > 500):
    indirimli_tutar = sepet * 0.90
    print("İndirim uygulandı.")
    print("Yeni sepet tutarı:", indirimli_tutar, "TL")
else:
    print("İndirim uygulanmadı.")
    print("Sepet tutarı:", sepet, "TL")