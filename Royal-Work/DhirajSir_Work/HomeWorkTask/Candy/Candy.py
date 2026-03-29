import os
import time
import random
import msvcrt

width = 40
height = 20
basket_width = 7
basket_x = width // 2 - basket_width // 2

score = 0
life = 5

os.system("cls")

while life > 0:
    candy_x = random.randint(1, width - 2)
    candy_y = 1

    while candy_y <= height:
        # Handle real-time input
        while msvcrt.kbhit():
            key = msvcrt.getch()
            if key in (b'a', b'A') and basket_x > 0:
                basket_x -= 1
            elif key in (b'd', b'D') and basket_x + basket_width < width:
                basket_x += 1

        # Move cursor to home position instead of clearing screen
        print("\033[H\033[J", end="", flush=True)

        for y in range(1, height + 1):
            for x in range(0, width):
                if x == candy_x and y == candy_y:
                    print("0", end="")
                elif y == height - 1 and (x == basket_x or x == basket_x + basket_width - 1):
                    print("#", end="")
                elif y == height and basket_x <= x < basket_x + basket_width:
                    print("#", end="")
                else:
                    print(" ", end="")
            print()

        print(f"Score: {score}   Life: {life}", flush=True)

        candy_y += 1
        time.sleep(0.12)

    if basket_x <= candy_x < basket_x + basket_width:
        score += 1
    else:
        life -= 1

os.system("cls")
print("GAME OVER")
print("Final Score:", score)
