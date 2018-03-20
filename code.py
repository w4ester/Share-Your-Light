# External NeoPixel strip test on pin A1
# Just 8 pixels to start
import board
import neopixel
import time

strip = neopixel.NeoPixel(board.A1, 8, brightness=0.1, auto_write=False)

while True:
    for i in range(8):
        strip.fill((0, 0, 0))
        strip[i] = (255, 200, 150)
        strip.show()
        time.sleep(0.1)
