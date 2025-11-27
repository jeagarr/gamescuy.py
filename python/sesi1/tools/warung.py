import main

def start():
    while True:
        print("ini warung apps!")
        harga = int(input("Total Harga : "))
        playAgain = input("Kembali ke menu utama? [Y/N] ").upper()

        if playAgain == "Y":
            main.menu()
        

if __name__ == "__main__":
    start()