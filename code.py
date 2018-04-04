# Share-Your-Light - cycling community messages
import board
import neopixel
import analogio
import time
from animations import scroll_message

MATRIX_PIN = board.A1
WIDTH = 32
HEIGHT = 8
NUM_PIXELS = WIDTH * HEIGHT

matrix = neopixel.NeoPixel(MATRIX_PIN, NUM_PIXELS, brightness=0.1, auto_write=False)
light_sensor = analogio.AnalogIn(board.LIGHT)

MESSAGES = [
    "WE LIFT AS WE CLIMB",
    "YOU ARE NOT ALONE",
    "LIGHT THE WAY FORWARD",
    "STRONGER TOGETHER",
]

WARM_WHITE = (255, 200, 150)

current_message = 0
frame = 0
last_switch = time.monotonic()

while True:
    if light_sensor.value < 500:
        matrix.brightness = 0.4
    else:
        matrix.brightness = 0.1

    now = time.monotonic()
    if now - last_switch > 15:
        current_message = (current_message + 1) % len(MESSAGES)
        last_switch = now

    scroll_message(matrix, MESSAGES[current_message], WARM_WHITE, frame, WIDTH, HEIGHT)
    matrix.show()
    frame += 1
    time.sleep(0.08)
