"""
Share-Your-Light - Wearable Community Garment
Circuit Playground Express + 8x32 NeoPixel Matrix

The idea: a garment that literally lights up with messages
of support and solidarity. When it's dark, it gets brighter.
When you move, it responds. The tech serves the message.

Hardware:
  - Adafruit Circuit Playground Express (CPX)
  - 8x32 Flexible NeoPixel Matrix on pin A1
  - Powered by 3xAAA battery pack with JST connector
  - Connected via conductive thread + snap fasteners

CircuitPython 3.x - just drag this file onto CIRCUITPY drive.
"""

import time
import board
import neopixel
import analogio

from animations import (
    scroll_message, color_wave, breathing_glow,
    community_pulse, clear_all
)

# Built-in CPX NeoPixels (10 LEDs in a ring)
cpx_pixels = neopixel.NeoPixel(board.NEOPIXEL, 10, brightness=0.1, auto_write=False)

# External 8x32 flexible NeoPixel matrix on A1
MATRIX_PIN = board.A1
MATRIX_WIDTH = 32
MATRIX_HEIGHT = 8
NUM_PIXELS = MATRIX_WIDTH * MATRIX_HEIGHT
matrix = neopixel.NeoPixel(MATRIX_PIN, NUM_PIXELS, brightness=0.1, auto_write=False)

# Light sensor for auto-brightness
light_sensor = analogio.AnalogIn(board.LIGHT)

# Community messages that scroll across the matrix
MESSAGES = [
    "WE LIFT AS WE CLIMB",
    "YOU ARE NOT ALONE",
    "LIGHT THE WAY FORWARD",
    "STRONGER TOGETHER",
]

# Colors
WARM_WHITE = (255, 200, 150)
SOFT_GOLD = (255, 180, 50)
COMMUNITY_BLUE = (50, 100, 255)
HOPE_GREEN = (50, 255, 100)

MESSAGE_COLORS = [WARM_WHITE, SOFT_GOLD, COMMUNITY_BLUE, HOPE_GREEN]

# Mode tracking
current_message = 0
mode = "scroll"  # scroll, wave, breathe, community

# Brightness thresholds
DARK_THRESHOLD = 500     # Below this = dark environment
BRIGHT_THRESHOLD = 2000  # Above this = bright environment


def read_light():
    """Read ambient light level (0-65535)."""
    return light_sensor.value


def auto_brightness():
    """Adjust brightness based on ambient light.

    In the dark (community night walks, vigils),
    the garment glows brighter so the message carries.
    In daylight, it dims to save battery.
    """
    light = read_light()
    if light < DARK_THRESHOLD:
        matrix.brightness = 0.4
        cpx_pixels.brightness = 0.3
    elif light < BRIGHT_THRESHOLD:
        matrix.brightness = 0.2
        cpx_pixels.brightness = 0.15
    else:
        matrix.brightness = 0.1
        cpx_pixels.brightness = 0.05


def show_status_ring(color):
    """Show a solid color on the CPX ring as a status indicator."""
    cpx_pixels.fill(color)
    cpx_pixels.show()


def next_message():
    """Cycle to the next community message."""
    global current_message
    current_message = (current_message + 1) % len(MESSAGES)


def run():
    """Main loop. Scrolls messages, responds to light."""
    global mode

    print("Share-Your-Light active")
    print("Messages loaded: {}".format(len(MESSAGES)))
    print("Messages loaded: {}".format(len(MESSAGES)))

    # Startup animation
    show_status_ring(SOFT_GOLD)
    breathing_glow(matrix, WARM_WHITE, cycles=2)
    clear_all(matrix, cpx_pixels)

    MESSAGE_INTERVAL = 15    frame = 0
    last_message_time = time.monotonic()
    MESSAGE_INTERVAL = 15  # seconds between message changes

    while True:
        auto_brightness()

        # Cycle messages every 15 seconds
        now = time.monotonic()
        if now - last_message_time > MESSAGE_INTERVAL:
            next_message()
            last_message_time = now

        msg = MESSAGES[current_message]
        color = MESSAGE_COLORS[current_message % len(MESSAGE_COLORS)]

        # Show scrolling message on matrix
        scroll_message(matrix, msg, color, frame, MATRIX_WIDTH, MATRIX_HEIGHT)

        # CPX ring shows a gentle pulse matching the message color
        community_pulse(cpx_pixels, color, frame)

        matrix.show()
        cpx_pixels.show()

        frame += 1
        time.sleep(0.08)


# Go
run()
