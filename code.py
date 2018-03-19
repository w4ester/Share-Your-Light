# CPX light sensor + breathing effect
import board
import neopixel
import analogio
import time
import math

pixels = neopixel.NeoPixel(board.NEOPIXEL, 10, brightness=0.1, auto_write=False)
light = analogio.AnalogIn(board.LIGHT)

WARM_WHITE = (255, 200, 150)

frame = 0
while True:
    # Auto brightness
    level = light.value
    if level < 500:
        max_bright = 0.4
    else:
        max_bright = 0.15

    # Breathing effect
    brightness = (math.sin(frame * 0.05) + 1.0) / 2.0
    brightness = brightness * max_bright

    r, g, b = WARM_WHITE
    pixels.fill((int(r * brightness), int(g * brightness), int(b * brightness)))
    pixels.show()

    frame += 1
    time.sleep(0.03)
