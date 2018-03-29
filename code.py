# Scrolling community message
import board
import neopixel
import time
from animations import scroll_message

MATRIX_PIN = board.A1
WIDTH = 32
HEIGHT = 8
NUM_PIXELS = WIDTH * HEIGHT

matrix = neopixel.NeoPixel(MATRIX_PIN, NUM_PIXELS, brightness=0.1, auto_write=False)

WARM_WHITE = (255, 200, 150)

frame = 0
while True:
    scroll_message(matrix, "WE LIFT AS WE CLIMB", WARM_WHITE, frame, WIDTH, HEIGHT)
    matrix.show()
    frame += 1
    time.sleep(0.08)
