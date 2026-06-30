import random

# baslangic sozlukleri
canlilar = {
    "oyuncu1": {"isim": "Bekleniyor...", "can": 120, "saldiri": 10, "savunma": 10, "silah": "Yok"},
    "oyuncu2": {"isim": "Bekleniyor...", "can": 120, "saldiri": 10, "savunma": 10, "silah": "Yok"},
    "boss": {"isim": "Büyük Canavar", "can": 300, "saldiri": 30, "savunma": 20}
}

silahlar = {
    "Mızrak": {"duz_saldiri": 15, "kritik_saldiri": 30, "savunma": 5, "kritik_sans": 65},
    "Ağır Kılıç": {"duz_saldiri": 25, "kritik_saldiri": 40, "savunma": 10, "kritik_sans": 45},
    "Hafif Kılıç": {"duz_saldiri": 10, "kritik_saldiri": 20, "savunma": 5, "kritik_sans": 75},
    "Yay": {"duz_saldiri": 20, "kritik_saldiri": 35, "savunma": 0, "kritik_sans": 55}
}

silah_listesi = list(silahlar.keys())

# oyunun girisi
try: 
    oyuncu_sayisi = int(input("Hoş Geldiniz. Lütfen oyuncu sayısını giriniz (1 veya 2): "))
    
    if oyuncu_sayisi not in [1, 2]:
        print("Geçersiz oyuncu sayısı. Lütfen 1 veya 2 giriniz.")
        oyuncu_sayisi = 0
        
except ValueError: 
    print("Lütfen sadece sayısal bir değer yazın!")
    oyuncu_sayisi = 0

# tek oyunculu sistem
if oyuncu_sayisi == 1:
    
    print("\n--- Tek kişilik mod seçildi. ---")
    isim = input("Birinci oyuncunun ismini giriniz: ")
    canlilar["oyuncu1"]["isim"] = isim
    
    print("\nOlamaz, bir canavar sahada belirdi. Acilen bir silah bulup sahaya çık.")
    
    secilen_silah = random.choice(silah_listesi)
    
    print(f"Yerden bir {secilen_silah} buldun!")
    
    canlilar["oyuncu1"]["silah"] = secilen_silah
    canlilar["oyuncu1"]["saldiri"] += silahlar[secilen_silah]["duz_saldiri"]
    canlilar["oyuncu1"]["savunma"] += silahlar[secilen_silah]["savunma"]
    
    guncel_saldiri = canlilar["oyuncu1"]["saldiri"]
    guncel_savunma = canlilar["oyuncu1"]["savunma"]
    guncel_can = canlilar["oyuncu1"]["can"]
    
    print(f"Silahını seçtin. Güncel değerlerin bu şekilde: Can: {guncel_can} , Saldırı: {guncel_saldiri} , Savunma: {guncel_savunma}")

    # saldiri ani
    print("\n=== SAVAŞ BAŞLADI! ===")
    
    while canlilar["oyuncu1"]["can"] > 0 and canlilar["boss"]["can"] > 0:
        
        input("\n[Saldırmak için ENTER'a bas!] ")

        kritik = silahlar[secilen_silah]["kritik_saldiri"] - silahlar[secilen_silah]["duz_saldiri"]
        kritik_hasar = canlilar["oyuncu1"]["saldiri"] + kritik
        
        import random
        
        # oyuncu saldiri
        ihtimal = random.randint(1,100)
        
        if ihtimal <= silahlar[secilen_silah]["kritik_sans"]:
            
            canlilar["boss"]["can"] -= kritik_hasar
            print(f"\n{isim} kritik vuruş yaptı! {kritik_hasar} hasar verdi.")
            print(f"\n{canlilar['boss']['isim']}'un {canlilar['boss']['can']} canı kaldı.")
        
        else:
            canlilar["boss"]["can"] -= canlilar["oyuncu1"]["saldiri"]
            print(f"\nNormal vuruş yaptı! {canlilar['oyuncu1']['saldiri']} hasar verdi.")
            print(f"\n{canlilar['boss']['isim']}'un {canlilar['boss']['can']} canı kaldı.")

        if canlilar["boss"]["can"] <= 0:
                print(f"\nTebrikler {isim}! Büyük Canavarı yendin!")
                break

        # boss saldiri
        canavar_hit = random.randint(0,1)
        
        if canavar_hit == 0:
            
            canlilar["oyuncu1"]["can"] -= canlilar["boss"]["saldiri"]
            print(f"\n{canlilar['boss']['isim']} saldırdı! {isim} , {canlilar['boss']['saldiri']} hasar aldı.")
            print(f"\n{canlilar['oyuncu1']['isim']} {canlilar['oyuncu1']['can']} canı kaldı.")
        
        else:
            
            print(f"\n{canlilar['boss']['isim']} saldırdı ama {isim} savunmayı başardı!")
            print(f"\n{canlilar ['oyuncu1']['isim']} {canlilar ['oyuncu1']['can']} canı var.")

        if canlilar["oyuncu1"]["can"] <= 0:
                print(f"\nMaalesef Büyük Canavar kazandı. {isim} yenildi!")
                break
        


# iki oyunculu sistem
elif oyuncu_sayisi == 2:
    
    print("\n--- İki kişilik mod seçildi. ---")
    isim1 = input("Birinci oyuncunun ismini giriniz: ")
    isim2 = input("İkinci oyuncunun ismini giriniz: ")
    
    canlilar["oyuncu1"]["isim"] = isim1  
    canlilar["oyuncu2"]["isim"] = isim2
    
    print("\nOlamaz, bir canavar sahada belirdi. Acilen ekipmanları seçip sahaya çıkın.")
    
    # birinci oyuncu secimi
    print(f"\n[{canlilar['oyuncu1']['isim']}] için random ekipman seçiliyor...")
    secilen_silah1 = random.choice(silah_listesi)
    print(f"Yerden bir {secilen_silah1} buldun!")
          
    canlilar["oyuncu1"]["silah"] = secilen_silah1
    canlilar["oyuncu1"]["saldiri"] += silahlar[secilen_silah1]["duz_saldiri"]
    canlilar["oyuncu1"]["savunma"] += silahlar[secilen_silah1]["savunma"]

    guncel_saldiri1 = canlilar["oyuncu1"]["saldiri"]
    guncel_savunma1 = canlilar["oyuncu1"]["savunma"]
    guncel_can1 = canlilar["oyuncu1"]["can"]
    
    print(f"{isim1} Silahını seçti. Güncel değerleri bu şekilde: Can: {guncel_can1} , Saldırı: {guncel_saldiri1} , Savunma: {guncel_savunma1}")

    # ikinci oyuncu secimi
    print(f"\n[{canlilar['oyuncu2']['isim']}] için random ekipman seçiliyor...")
    secilen_silah2 = random.choice(silah_listesi)
    print(f"Yerden bir {secilen_silah2} buldun!")
          
    canlilar["oyuncu2"]["silah"] = secilen_silah2
    canlilar["oyuncu2"]["saldiri"] += silahlar[secilen_silah2]["duz_saldiri"]
    canlilar["oyuncu2"]["savunma"] += silahlar[secilen_silah2]["savunma"]

    guncel_saldiri2 = canlilar["oyuncu2"]["saldiri"]
    guncel_savunma2 = canlilar["oyuncu2"]["savunma"]
    guncel_can2 = canlilar["oyuncu2"]["can"]
    
    print(f"{isim2} Silahını seçti. Güncel değerleri bu şekilde: Can: {guncel_can2} , Saldırı: {guncel_saldiri2} , Savunma: {guncel_savunma2}")

    # saldiri ani
    print("\n=== SAVAŞ BAŞLADI! ===")
    
    while (canlilar["oyuncu1"]["can"] > 0 or canlilar["oyuncu2"]["can"] > 0) and canlilar["boss"]["can"] > 0:
        
        # oyuncu1 saldiri sirasi
        if canlilar["oyuncu1"]["can"] > 0:
            input(f"\n[{isim1} saldırmak için ENTER'a bas!] ")
            
            kritik1 = silahlar[secilen_silah1]["kritik_saldiri"] - silahlar[secilen_silah1]["duz_saldiri"]
            kritik_hasar1 = canlilar["oyuncu1"]["saldiri"] + kritik1
            
            ihtimal1 = random.randint(1, 100)
            
            if ihtimal1 <= silahlar[secilen_silah1]["kritik_sans"]:
                canlilar["boss"]["can"] -= kritik_hasar1
                print(f"\n{isim1} kritik vuruş yaptı! {kritik_hasar1} hasar verdi.")
                print(f"{canlilar['boss']['isim']}'un {canlilar['boss']['can']} canı kaldı.")
            else:
                canlilar["boss"]["can"] -= canlilar["oyuncu1"]["saldiri"]
                print(f"\n{isim1} normal vuruş yaptı! {canlilar['oyuncu1']['saldiri']} hasar verdi.")
                print(f"{canlilar['boss']['isim']}'un {canlilar['boss']['can']} canı kaldı.")

            if canlilar["boss"]["can"] <= 0:
                print(f"\nTebrikler {isim1}! Büyük Canavarı yendin!")
                break

        # 2. oyuncu saldiri sirasi
        if canlilar["oyuncu2"]["can"] > 0:
            input(f"\n[{isim2} saldırmak için ENTER'a bas!] ")
            
            kritik2 = silahlar[secilen_silah2]["kritik_saldiri"] - silahlar[secilen_silah2]["duz_saldiri"]
            kritik_hasar2 = canlilar["oyuncu2"]["saldiri"] + kritik2
            
            ihtimal2 = random.randint(1, 100)
            
            if ihtimal2 <= silahlar[secilen_silah2]["kritik_sans"]:
                canlilar["boss"]["can"] -= kritik_hasar2
                print(f"\n{isim2} kritik vuruş yaptı! {kritik_hasar2} hasar verdi.")
                print(f"{canlilar['boss']['isim']}'un {canlilar['boss']['can']} canı kaldı.")
            else:
                canlilar["boss"]["can"] -= canlilar["oyuncu2"]["saldiri"]
                print(f"\n{isim2} normal vuruş yaptı! {canlilar['oyuncu2']['saldiri']} hasar verdi.")
                print(f"{canlilar['boss']['isim']}'un {canlilar['boss']['can']} canı kaldı.")

            if canlilar["boss"]["can"] <= 0:
                print(f"\nTebrikler {isim2}! Büyük Canavarı yendin!")
                break

        
        # boss saldiri sirasi
        hayatta_kalanlar = []
        if canlilar["oyuncu1"]["can"] > 0:
            hayatta_kalanlar.append("oyuncu1")
        if canlilar["oyuncu2"]["can"] > 0:
            hayatta_kalanlar.append("oyuncu2")
            
        if hayatta_kalanlar:
            hedef_oyuncu = random.choice(hayatta_kalanlar)
            hedef_isim = canlilar[hedef_oyuncu]["isim"]
            
            input(f"\n[{canlilar['boss']['isim']} saldırmak üzere! ENTER'a bas...] ")
            canavar_hit = random.randint(0, 1)
            
            if canavar_hit == 0:
                
                boss_hasar = canlilar["boss"]["saldiri"] - canlilar[hedef_oyuncu]["savunma"]
                if boss_hasar < 0:
                    boss_hasar = 0
                    
                canlilar[hedef_oyuncu]["can"] -= boss_hasar
                print(f"\n{canlilar['boss']['isim']} saldırdı! {hedef_isim}, {boss_hasar} hasar aldı.")
                print(f"{hedef_isim} için güncel can: {max(0, canlilar[hedef_oyuncu]['can'])}")
            else:
                print(f"\n{canlilar['boss']['isim']} saldırdı ama {hedef_isim} savunmayı başardı!")
                print(f"{hedef_isim} için güncel can: {canlilar[hedef_oyuncu]['can']}")

        
        if canlilar["oyuncu1"]["can"] <= 0 and canlilar["oyuncu2"]["can"] <= 0:
            print(f"\nMaalesef Büyük Canavar kazandı. İki oyuncu da yenildi!")
            break

    












