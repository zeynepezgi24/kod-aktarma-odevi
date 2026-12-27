while True:
    print("\n=====KULLANICI MENÜSÜ=====")
    print("1-Sepet ve İndirim Hesaplama")
    print("2-Sistem Durum Raporu")
    print("3-Çıkış")
    secim=input("Lütfen seçiminizi yapınız").strip()
    if secim=="1":
        print("\n---SEPET VE İNDİRİM HESAPLAMA---")
        try:
            fiyat=float(input("Sepet toplamını giriniz:"))
            indirim=float(input("İndirim oranını giriniz(%):"))
            indirim_tutari=fiyat*indirim/100
            odenecek_tutar=fiyat-indirim_tutari
            print("Sepet toplamı:",fiyat,"TL")
            print("İndirim tutarı:",indirim_tutari,"TL")
            print("Ödenecek tutar:",odenecek_tutar,"TL")
        except ValueError:
            print("Hatalı giriş!Lütfen sayısal değer giriniz.")
    elif secim=="2":
        print("\n---SİSTEM DURUM RAPORU---")
        print("Sistem çalışıyor.")
        print("Menü aktif.")
        print("Döngü çalışmaya devam ediyor.")
    elif secim=="3":
        print("\nProgramdan çıkış yapılıyor...")
        break
    else:
        print("Hatalı seçim!Lütfen 1,2 veya 3 giriniz.")

