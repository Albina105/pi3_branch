import time
import os


heart = [
    " **        **  ",
    " *****    *****",
    "   ********** ",
    "     ******   ",
    "      ****    ",
    "       **     "
]
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')
clear()
for line in heart:
    print(line)
time.sleep(1)
print("\n     I love you ❤")