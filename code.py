# First test - just light up the built-in NeoPixels
import board
import neopixel
import time

pixels = neopixel.NeoPixel(board.NEOPIXEL, 10, brightness=0.1)

while True:
    pixels.fill((255, 200, 150))  # warm white
    time.sleep(1)
    pixels.fill((0, 0, 0))
    time.sleep(1)
