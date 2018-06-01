"""
Share-Your-Light - Wearable Community Garment
Circuit Playground Express + 8x32 NeoPixel Matrix

Hardware:
  - Adafruit Circuit Playground Express (CPX)
  - 8x32 Flexible NeoPixel Matrix on pin A1
  - 3xAAA battery pack with JST connector
  - Connected via conductive thread + snap fasteners
"""

import board
import neopixel
import analogio
import time
from animations import (
    scroll_message, color_wave, breathing_glow,
    community_pulse, clear_all
)

cpx_pixels = neopixel.NeoPixel(board.NEOPIXEL, 10, brightness=0.1, auto_write=False)

MATRIX_PIN = board.A1
MATRIX_WIDTH = 32
MATRIX_HEIGHT = 8
NUM_PIXELS = MATRIX_WIDTH * MATRIX_HEIGHT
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

current_message = 0
DARK_THRESHOLD = 500
BRIGHT_THRESHOLD = 2000


def auto_brightness():
    light = light_sensor.value
    if light < DARK_THRESHOLD:
        matrix.brightness = 0.4
        cpx_pixels.brightness = 0.3
    elif light < BRIGHT_THRESHOLD:
        matrix.brightness = 0.2
        cpx_pixels.brightness = 0.15
    else:
        matrix.brightness = 0.1
        cpx_pixels.brightness = 0.05


def next_message():
    global current_message
    current_message = (current_message + 1) % len(MESSAGES)


def run():
    print("Share-Your-Light active")

    breathing_glow(matrix, WARM_WHITE, cycles=2)
    clear_all(matrix, cpx_pixels)

    frame = 0
    last_switch = time.monotonic()

    while True:
        auto_brightness()

        now = time.monotonic()
        if now - last_switch > 20:
            next_message()
            last_switch = now

        color = MESSAGE_COLORS[current_message % len(MESSAGE_COLORS)]
        scroll_message(matrix, MESSAGES[current_message], color, frame, MATRIX_WIDTH, MATRIX_HEIGHT)
        community_pulse(cpx_pixels, color, frame)

        matrix.show()
        cpx_pixels.show()
        frame += 1
        time.sleep(0.08)


run()
