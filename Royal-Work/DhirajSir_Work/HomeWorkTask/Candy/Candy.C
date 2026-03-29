#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <windows.h>

int main() {
    int width = 40;
    int height = 20;
    int basketWidth = 7;
    int basketX = width / 2 - basketWidth / 2;

    int candyX, candyY;
    int score = 0, life = 5;

    srand(time(NULL));

    while (life > 0) {
        // Initialize new candy
        candyX = (rand() % (width - 2)) + 2;
        candyY = 1;

        while (candyY <= height) {
            // Real-time input
            if (GetAsyncKeyState('A') & 0x8000) { // Move left
                if (basketX > 1) basketX--;
            }
            if (GetAsyncKeyState('D') & 0x8000) { // Move right
                if (basketX + basketWidth < width) basketX++;
            }

            system("cls"); // Clear screen

            // Draw game
            for (int y = 1; y <= height; y++) {
                for (int x = 1; x <= width; x++) {
                    if (x == candyX && y == candyY) {
                        printf("0"); // Candy
                    }
                    else if (y == height - 1 &&
                             (x == basketX || x == basketX + basketWidth - 1)) {
                        printf("#"); // Basket top
                    }
                    else if (y == height &&
                             x >= basketX && x < basketX + basketWidth) {
                        printf("#"); // Basket bottom
                    }
                    else {
                        printf(" ");
                    }
                }
                printf("\n");
            }

            printf("Score: %d   Life: %d\n", score, life);

            candyY++;       // Candy falls
            Sleep(120);     // Falling speed
        }

        // Check if candy caught
        if (candyX >= basketX && candyX < basketX + basketWidth)
            score++;
        else
            life--;
    }

    system("cls");
    printf("GAME OVER\n");
    printf("Final Score: %d\n", score);

    return 0;
}
