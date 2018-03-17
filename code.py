# CPX NeoPixel ring test - color cycling
import board
import neopixel
import time

pixels = neopixel.NeoPixel(board.NEOPIXEL, 10, brightness=0.1, auto_write=False)

colors = [
    (255, 200, 150),  # warm white
    (255, 180, 50),   # gold
    (50, 100, 255),   # blue
    (50, 255, 100),   # green
]

while True:
    for color in colors:
        pixels.fill(color)
        pixels.show()
        time.sleep(2)
