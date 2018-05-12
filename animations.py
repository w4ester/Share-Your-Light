# Simple 5x7 bitmap font for scrolling text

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
    return FONT.get(char.upper(), FONT[' '])

def message_to_columns(message):
    columns = []
    for i, char in enumerate(message):
        columns.extend(get_char_columns(char))
        if i < len(message) - 1:
            columns.append(0x00)
    return columns

import math

def pixel_index(x, y, width):
    if y % 2 == 0:
        return y * width + x
    else:
        return y * width + (width - 1 - x)

def scroll_message(pixels, message, color, frame, width=32, height=8):
    """Scroll text across the matrix."""
    columns = message_to_columns(message)
    total_cols = len(columns)
    if total_cols == 0:
        return

    offset = frame % (total_cols + width)

    for x in range(width):
        col_idx = (x + offset - width) % total_cols
        if x + offset < width:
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

import time as _time

def breathing_glow(pixels, color, cycles=3, steps=30):
    r, g, b = color
    for cycle in range(cycles):
        for step in range(steps):
            brightness = step / float(steps)
            pixels.fill((int(r * brightness), int(g * brightness), int(b * brightness)))
            pixels.show()
            _time.sleep(0.03)
        for step in range(steps, 0, -1):
            brightness = step / float(steps)
            pixels.fill((int(r * brightness), int(g * brightness), int(b * brightness)))
            pixels.show()
            _time.sleep(0.03)

def color_wave(pixels, base_color, frame, speed=0.1):
    r, g, b = base_color
    for i in range(len(pixels)):
        phase = (i + frame) * speed
        brightness = (math.sin(phase) + 1.0) / 2.0
        pixels[i] = (int(r * brightness), int(g * brightness), int(b * brightness))
def community_pulse(pixels, color, frame, speed=0.05):
    r, g, b = color
    phase = frame * speed
    brightness = (math.sin(phase) + 1.0) / 2.0
    brightness = 0.3 + (brightness * 0.7)
    pixels.fill((int(r * brightness), int(g * brightness), int(b * brightness)))

def clear_all(*pixel_strips):
    for strip in pixel_strips:
        strip.fill((0, 0, 0))
        strip.show()
