def dosya_oku():
    gorev_listesi = []
    
    try:
        with open("todolist.txt", "r", encoding="utf-8") as dosya:
            satirlar = dosya.readlines()
            gorev_listesi = [satir.strip() for satir in satirlar]
            
    except FileNotFoundError:
        print("\nListe boş! Liste oluşturuluyor...")
        with open("todolist.txt", "w", encoding="utf-8") as dosya:
            pass
        
    return gorev_listesi

def dosyaya_ekle(gorev):

    try:
        with open("todolist.txt", "a", encoding="utf-8") as dosya:
            dosya.write(f"{gorev}\n")
            
    except FileNotFoundError:
        print("Liste boş! Liste oluşturuluyor...")
        with open("todolist.txt", "w", encoding="utf-8") as dosya:
            pass

def dosyadan_sil(silinecek_gorev):
    
    try:
            satirlar = dosya_oku()

            try:
                if silinecek_gorev <= len(satirlar):
                    satirlar.pop(silinecek_gorev-1)
                    with open("todolist.txt", "w", encoding="utf-8") as dosya:
                        for satir in satirlar:
                            dosya.write(f"{satir}\n")
                else:
                    print("Seçtiğiniz görev bulunamamaktadır!")
                
            except ValueError:
                print("Lütfen sadece sayı giriniz!")
    
    except FileNotFoundError:
        print("Liste boş! Liste oluşturuluyor...")
        with open("todolist.txt", "w", encoding="utf-8") as dosya:
            pass
def main():
    print("--- TODO UYGULAMASI BAŞLATILDI ---")
    while True:
        print("\nYapmak istediğiniz işlemi seçin:\n1-)Görevleri listele\n2-)Görev ekle\n3-)Görev sil\n4-)Çıkış yap\n")
        secim = input()

        if secim == "1":
            gorevler = dosya_oku()
            if len(gorevler)<=0:
                print("\nListe boş!")
            else:
                for index, gorev in enumerate(gorevler, start=1):
                    print(index, gorev)

        elif secim == "2":
            gorev = input("\nEklemek istediğiniz görevi yazınız: ")
            dosyaya_ekle(gorev)

        elif secim == "3":
            try:
                gorev = int(input("\nSilmek istediğiniz görevin numarasını yazınız: "))
                dosyadan_sil(gorev)
            except ValueError:
                print("Lütfen sadece sayı giriniz!")

        elif secim == "4":
            print("Tekrar görüşmek üzere...")
            break
        
        else:
            print("Hatalı bir seçim yaptınız! Başa dönüyorsunuz...")

if __name__ == "__main__":
    main()