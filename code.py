# External 8x32 NeoPixel matrix test
# 256 pixels total, connected on A1
import board
import neopixel
import time

MATRIX_PIN = board.A1
WIDTH = 32
HEIGHT = 8
NUM_PIXELS = WIDTH * HEIGHT

matrix = neopixel.NeoPixel(MATRIX_PIN, NUM_PIXELS, brightness=0.1, auto_write=False)

# Simple test: fill one row at a time
for row in range(HEIGHT):
    for col in range(WIDTH):
        idx = row * WIDTH + col
        matrix[idx] = (255, 200, 150)
    matrix.show()
    time.sleep(0.5)

time.sleep(2)
matrix.fill((0, 0, 0))
matrix.show()

print("Matrix test complete - {} pixels".format(NUM_PIXELS))
