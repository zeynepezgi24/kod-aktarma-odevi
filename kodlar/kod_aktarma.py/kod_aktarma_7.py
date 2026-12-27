import random


def sayi_tahmin_oyunu(min_sayi=1, max_sayi=50, toplam_hak=5, debug_gizli_sayi=False):
    gizli_sayi = random.randint(min_sayi, max_sayi)
    kalan_hak = toplam_hak

    print(f"=== Sayı Tahmin Oyunu ({min_sayi} - {max_sayi} arası) ===")
    print(f"Toplam hakkınız: {kalan_hak}")
    print(f"Not: {min_sayi}-{max_sayi} aralığı dışındaki sayılar hak yemez ve uyarı verir.\n")

    if debug_gizli_sayi:
        print(f"[DEBUG - Gizli Sayı]: {gizli_sayi}")

    while kalan_hak > 0:
        try:
            tahmin = int(input(f"Kalan Hakkınız ({kalan_hak}) - Tahmininiz: "))
        except ValueError:
            print("Uyarı: Lütfen geçerli bir tam sayı giriniz! (Hak eksilmedi.)\n")
            continue

        # Geçerli aralık (1-50) dışındaki girişlerde hak düşürmeden döngü başına dön
        if tahmin < min_sayi or tahmin > max_sayi:
            print(
                f"Uyarı: {min_sayi} ile {max_sayi} arasında bir sayı girmelisiniz! "
                f"Kalan Hakkınız ({kalan_hak}) korundu.\n"
            )
            continue

        # Geçerli bir tahmin yapıldı, hakkı 1 azalt
        kalan_hak -= 1

        if tahmin == gizli_sayi:
            kullanilan_hak = toplam_hak - kalan_hak
            print(f"\nTebrikler! Gizli sayıyı ({gizli_sayi}) {kullanilan_hak}. denemede buldunuz!")
            break
        elif tahmin < gizli_sayi:
            print("İpucu: Daha BÜYÜK bir sayı deneyin.")
        else:
            print("İpucu: Daha KÜÇÜK bir sayı deneyin.")

        if kalan_hak > 0:
            print(f"Kalan Hakkınız: {kalan_hak}\n")
        else:
            print(f"\nHakkınız bitti! Gizli sayı {gizli_sayi} idi.")

    print("Oyun sona erdi. Döngü sonrası işlemler tamamlandı.")


if __name__ == "__main__":
    # Test sırasında gizli sayıyı görmek isterseniz debug_gizli_sayi=True yapabilirsiniz.
    sayi_tahmin_oyunu(min_sayi=1, max_sayi=50, toplam_hak=5, debug_gizli_sayi=False)