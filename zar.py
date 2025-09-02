from random import randint
import time
while True:
    try:
        player = input("Oyuncu sayısı: ")
        a = 1
        for x in range(0,int(player)):
            while True:
                zar_at = input(f" 🎲 Başlatmak için start yazin {a}.oyuncu: ").strip().lower()
                if zar_at=="start":
                    hak = 3
                    count = 1
                    zar_list = []
                    while 0<hak:
                        zar =randint(1,6)
                        print(f"\r{count}.zar : {zar} 🎲",end="")
                        time.sleep(0.7)
                        zar_list.append(zar)
                        count+=1
                        hak-=1
                    a+=1

                    print("\n")
                    for ix,x in enumerate(zar_list):
                        print(f"{ix+1}.zar -> {x}")
                    break
                else:
                    print("lütfen start yazin.\n")
        print("\nOyun bitti")
        break
    except:
        print("hata!")
