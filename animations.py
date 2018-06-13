"""
Animation helpers for Share-Your-Light.

All the LED animation logic lives here so code.py
stays clean and focused on the message cycling.

These work with any NeoPixel strip/matrix.
CircuitPython 3.x compatible.
"""

import time
import math


# Simple 5x7 font for capital letters + space
# Each letter is 5 columns wide, 7 rows tall
# Stored as column bitmasks (LSB = top row)
FONT = {
    'A': [0x7E, 0x09, 0x09, 0x09, 0x7E],
    'B': [0x7F, 0x49, 0x49, 0x49, 0x36],
    'C': [0x3E, 0x41, 0x41, 0x41, 0x22],
    'D': [0x7F, 0x41, 0x41, 0x41, 0x3E],
    'E': [0x7F, 0x49, 0x49, 0x49, 0x41],
    'F': [0x7F, 0x09, 0x09, 0x09, 0x01],
    'G': [0x3E, 0x41, 0x49, 0x49, 0x3A],
    'H': [0x7F, 0x08, 0x08, 0x08, 0x7F],
    'I': [0x00, 0x41, 0x7F, 0x41, 0x00],
    'J': [0x20, 0x40, 0x40, 0x40, 0x3F],
    'K': [0x7F, 0x08, 0x14, 0x22, 0x41],
    'L': [0x7F, 0x40, 0x40, 0x40, 0x40],
    'M': [0x7F, 0x02, 0x04, 0x02, 0x7F],
    'N': [0x7F, 0x04, 0x08, 0x10, 0x7F],
    'O': [0x3E, 0x41, 0x41, 0x41, 0x3E],
    'P': [0x7F, 0x09, 0x09, 0x09, 0x06],
    'Q': [0x3E, 0x41, 0x51, 0x21, 0x5E],
    'R': [0x7F, 0x09, 0x19, 0x29, 0x46],
    'S': [0x26, 0x49, 0x49, 0x49, 0x32],
    'T': [0x01, 0x01, 0x7F, 0x01, 0x01],
    'U': [0x3F, 0x40, 0x40, 0x40, 0x3F],
    'V': [0x1F, 0x20, 0x40, 0x20, 0x1F],
    'W': [0x3F, 0x40, 0x30, 0x40, 0x3F],
    'X': [0x63, 0x14, 0x08, 0x14, 0x63],
    'Y': [0x03, 0x04, 0x78, 0x04, 0x03],
    'Z': [0x61, 0x51, 0x49, 0x45, 0x43],
    ' ': [0x00, 0x00, 0x00, 0x00, 0x00],
    '!': [0x00, 0x00, 0x5F, 0x00, 0x00],
    "'": [0x00, 0x03, 0x00, 0x00, 0x00],
}


def get_char_columns(char):
    """Get the column data for a character."""
    return FONT.get(char.upper(), FONT[' '])


def message_to_columns(message):
    """Convert a string to a list of column bitmasks.

    Each character is 5 columns wide with 1 column
    gap between characters.
    """
    columns = []
    for i, char in enumerate(message):
        columns.extend(get_char_columns(char))
        if i < len(message) - 1:
            columns.append(0x00)  # 1-column gap
    return columns


def pixel_index(x, y, width):
    """Convert x,y to pixel index for zigzag matrix layout.

    NeoPixel matrices often zigzag: even rows go left-to-right,
    odd rows go right-to-left.
    """
    if y % 2 == 0:
        return y * width + x
    else:
        return y * width + (width - 1 - x)


def scroll_message(pixels, message, color, frame, width=32, height=8):
    """Scroll a text message across the matrix.

    The message wraps around continuously.
    Frame number controls scroll position.
    """
    columns = message_to_columns(message)
    total_cols = len(columns)

    if total_cols == 0:
        return

    # Scroll speed: 1 column per frame
    offset = frame % (total_cols + width)

    for x in range(width):
        col_idx = (x + offset - width) % total_cols
        if x + offset < width:
            # Still in the lead-in blank space
            col_data = 0x00
        else:
            col_data = columns[col_idx] if 0 <= col_idx < total_cols else 0x00

        for y in range(min(height, 7)):
            idx = pixel_index(x, y, width)
            if idx < len(pixels):
                if col_data & (1 << y):
                    pixels[idx] = color
                else:
                    pixels[idx] = (0, 0, 0)


def color_wave(pixels, base_color, frame, speed=0.1):
    """Rainbow-ish wave that flows through the strip.

    Used for celebration/acknowledgment moments.
    """
    r, g, b = base_color
    for i in range(len(pixels)):
        phase = (i + frame) * speed
        brightness = (math.sin(phase) + 1.0) / 2.0
        pixels[i] = (
            int(r * brightness),
            int(g * brightness),
            int(b * brightness),
        )


def breathing_glow(pixels, color, cycles=3, steps=30):
    """Gentle breathing effect. Blocking animation.

    Used for startup and transitions.
    """
    r, g, b = color
    for cycle in range(cycles):
        # Breathe in
        for step in range(steps):
            brightness = step / float(steps)
            pixels.fill((
                int(r * brightness),
                int(g * brightness),
                int(b * brightness),
            ))
            pixels.show()
            time.sleep(0.03)
        # Breathe out
        for step in range(steps, 0, -1):
            brightness = step / float(steps)
            pixels.fill((
                int(r * brightness),
                int(g * brightness),
                int(b * brightness),
            ))
            pixels.show()
            time.sleep(0.03)


def community_pulse(pixels, color, frame, speed=0.05):
    """Gentle pulsing on the CPX ring. Non-blocking.

    Creates a heartbeat-like rhythm to match
    the scrolling message on the matrix.
    """
    r, g, b = color
    phase = frame * speed
    brightness = (math.sin(phase) + 1.0) / 2.0
    brightness = 0.3 + (brightness * 0.7)  # Never fully off

    pixels.fill((
        int(r * brightness),
        int(g * brightness),
        int(b * brightness),
    ))


def clear_all(*pixel_strips):
    """Turn off all pixels on all strips."""
    for strip in pixel_strips:
        strip.fill((0, 0, 0))
        strip.show()
