import socket
from time import sleep

pcName = socket.gethostname()

def welcomeMassage():
    style = "=" * (len(pcName) + 6)
    print(style)
    print(f"== {pcName} ==")
    print(style)

def exitProgram():
    print("program akan dihentikan")
    sleep(1)
    print("3...")
    sleep(1)
    print("2...")
    sleep(1)
    print("1...")
    sleep(1)
    print("program berhasil dihentikan")


if __name__ == "__main__":
    welcomeMassage()
    exitProgram()