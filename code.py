# Share-Your-Light - messages + CPX ring status
import board
import neopixel
import analogio
import time
from animations import scroll_message

cpx_pixels = neopixel.NeoPixel(board.NEOPIXEL, 10, brightness=0.1, auto_write=False)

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
SOFT_GOLD = (255, 180, 50)

current_message = 0
frame = 0
last_switch = time.monotonic()

while True:
    if light_sensor.value < 500:
        matrix.brightness = 0.4
        cpx_pixels.brightness = 0.3
    else:
        matrix.brightness = 0.1
        cpx_pixels.brightness = 0.05

    now = time.monotonic()
    if now - last_switch > 15:
        current_message = (current_message + 1) % len(MESSAGES)
        last_switch = now

    scroll_message(matrix, MESSAGES[current_message], WARM_WHITE, frame, WIDTH, HEIGHT)

    # CPX ring shows a solid warm glow
    cpx_pixels.fill(SOFT_GOLD)

    matrix.show()
    cpx_pixels.show()
    frame += 1
    time.sleep(0.08)
