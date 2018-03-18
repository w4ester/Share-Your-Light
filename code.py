# CPX light sensor test
import board
import neopixel
import analogio
import time

pixels = neopixel.NeoPixel(board.NEOPIXEL, 10, brightness=0.1, auto_write=False)
light = analogio.AnalogIn(board.LIGHT)

while True:
    level = light.value
    print("Light: {}".format(level))

    if level < 500:
        pixels.brightness = 0.4
        pixels.fill((255, 200, 150))
    elif level < 2000:
        pixels.brightness = 0.2
        pixels.fill((255, 180, 50))
    else:
        pixels.brightness = 0.05
        pixels.fill((50, 100, 255))

    pixels.show()
    time.sleep(0.5)
