def sepet_hesapla():
    print("\n--- SEPET HESAPLAMA ---")
    toplam = 0.0

    while True:
        giris = input("Ürün fiyatı giriniz (bitirmek için 'q'): ").strip().lower()
        if giris == "q":
            break

        try:
            fiyat = float(giris.replace(",", "."))
            if fiyat < 0:
                print("Fiyat negatif olamaz. Lütfen geçerli bir değer girin.")
                continue
            toplam += fiyat
            print(f"Eklendi. Güncel sepet toplamı: {toplam:.2f} TL")
        except ValueError:
            print("Geçersiz fiyat! Lütfen sayısal bir değer veya 'q' girin.")

    print(f"Sepet işlemi tamamlandı. Genel Toplam: {toplam:.2f} TL")


def ana_menu():
    while True:
        print("\n--- ANA MENÜ ---")
        print("1 - Sepet Hesaplama")
        print("2 - Ayarlar / Bilgi")
        print("3 - Çıkış")

        secim = input("Seçiminiz (1/2/3): ").strip()

        # 3. Aşama - a: Geçersiz girişleri en başta filtreleyip döngü başına dön
        if secim != "1" and secim != "2" and secim != "3":
            print("\nHatalı Seçim! Girdiğiniz değer menü standartlarına uymuyor.")
            print("Lütfen yalnızca 1, 2 veya 3 değerlerinden birini giriniz.")
            continue

        if secim == "1":
            sepet_hesapla()
        elif secim == "2":
            print("\n--- AYARLAR / BİLGİ ---")
            print("Kod Asistanı v0.3 aktif.")
        elif secim == "3":
            print("\n=== PROGRAM BAŞARIYLA KAPATILDI ===")
            break


if __name__ == "__main__":
    ana_menu()