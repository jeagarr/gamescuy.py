from libs import welcomeMassage, exitProgram
from games import cuypy
from tools import warung

def menu():
    userOption = int(input(f"silahkan pilih menu program :\n1. Games CUYPY\n2. Warung Mini\n3. Keluar Program\n\nsilahkan pilih : "))

    if userOption == 1:
        cuypy.start()
    elif userOption == 2:
        warung.start()
    elif userOption == 3:
        exitProgram()
    else:
        print("pilihlah yang tersedia di menu!")

def main():
    welcomeMassage()
    menu()


if __name__ == "__main__":
   main()