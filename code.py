# Matrix test with zigzag pixel addressing
# NeoPixel matrices alternate direction each row
import board
import neopixel
import time

MATRIX_PIN = board.A1
WIDTH = 32
HEIGHT = 8
NUM_PIXELS = WIDTH * HEIGHT

matrix = neopixel.NeoPixel(MATRIX_PIN, NUM_PIXELS, brightness=0.1, auto_write=False)

def pixel_index(x, y):
    """Convert x,y to pixel index for zigzag layout."""
    if y % 2 == 0:
        return y * WIDTH + x
    else:
        return y * WIDTH + (WIDTH - 1 - x)

# Draw a diagonal line to test addressing
matrix.fill((0, 0, 0))
for i in range(min(WIDTH, HEIGHT)):
    idx = pixel_index(i * 4, i)
    matrix[idx] = (255, 100, 50)
matrix.show()

time.sleep(5)
print("Zigzag addressing test complete")
