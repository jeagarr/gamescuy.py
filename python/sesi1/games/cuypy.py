import random
import main

def start():
    while True:
        bentukGoa = "|_|"
        goaKosong = [bentukGoa] * 4
        
        cuypyPosition = random.randint(1, 4)
        
        goa = goaKosong.copy()
        goa[cuypyPosition - 1] = "|0_0|"

        goaKosong = ' '.join(goaKosong)
        goa = ' '.join(goa)

        print(f"Halo! Coba perhatikam Goa dibawah ini\n\n{goaKosong}\n")

        pilihanUser = int(input(f"Menurut kamu di goa berapa CUYPY berada? [1 / 2 / 3 / 4]: "))

        if pilihanUser == cuypyPosition:
            print(f"\n{goa}\n\nSelamat Kamu Menang!")
        else:
            print(f"\n{goa}\n\nMaaf Kamu Kalah!")

        playAgain = input("\n\n apakah ingin lanjut? [Y/N] : ").upper()
        if playAgain == "N":
            main.menu()

if __name__ == "__main__":
    start()