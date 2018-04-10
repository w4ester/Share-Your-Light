# Share-Your-Light - color-coded community messages
import board
import neopixel
import analogio
import time
from animations import scroll_message, community_pulse, breathing_glow, clear_all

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
COMMUNITY_BLUE = (50, 100, 255)
HOPE_GREEN = (50, 255, 100)

MESSAGE_COLORS = [WARM_WHITE, SOFT_GOLD, COMMUNITY_BLUE, HOPE_GREEN]

breathing_glow(matrix, WARM_WHITE, cycles=2)
clear_all(matrix, cpx_pixels)

current_message = 0
frame = 0
last_switch = time.monotonic()

while True:
    if light_sensor.value < 500:
        matrix.brightness = 0.4
        cpx_pixels.brightness = 0.3
    elif light_sensor.value < 2000:
        matrix.brightness = 0.2
        cpx_pixels.brightness = 0.15
    else:
        matrix.brightness = 0.1
        cpx_pixels.brightness = 0.05

    now = time.monotonic()
    if now - last_switch > 15:
        current_message = (current_message + 1) % len(MESSAGES)
        last_switch = now

    color = MESSAGE_COLORS[current_message % len(MESSAGE_COLORS)]
    scroll_message(matrix, MESSAGES[current_message], color, frame, WIDTH, HEIGHT)
    community_pulse(cpx_pixels, color, frame)

    matrix.show()
    cpx_pixels.show()
    frame += 1
    time.sleep(0.08)
