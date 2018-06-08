# Share-Your-Light

A wearable tech garment that scrolls messages of community support on a flexible LED matrix.

## What It Does

An 8x32 NeoPixel matrix sewn into a dark shirt scrolls messages like "WE LIFT AS WE CLIMB." Auto-adjusts brightness based on ambient light.

## Hardware

- Adafruit Circuit Playground Express (CPX)
- 8x32 Flexible NeoPixel Matrix
- Stainless steel conductive thread
- Metal snap fasteners
- 3xAAA battery pack

## Software

```
code.py          Main program - message cycling and auto-brightness
animations.py    LED animation helpers (scrolling text, breathing, pulse)
boot.py          Renames the USB drive to SHARELIGHT
```
CircuitPython 3.x. Just drag code.py onto the SHARELIGHT drive.

## Key Design: The Laundry Day Protocol

Uses modular snap disconnects so the brain and battery pop off for washing:

1. **Snap Fasteners** connect CPX to conductive thread traces
2. **Silicone Potting** waterproofs LED matrix solder joints
3. **Conductive Thread** replaces wires

Washing: Cold water, delicate cycle, hang dry.

## Why Wearable

The tech is secondary to the message. The point isn't "look at this cool LED thing" - it's "you matter, and someone took the time to build something that says so."

## The Messages

Default messages:
- "WE LIFT AS WE CLIMB"
- "YOU ARE NOT ALONE"
- "LIGHT THE WAY FORWARD"
- "STRONGER TOGETHER"

Students customize their own in code.py.

## How It Connects

This project tied the 2018 work together:
- **PowerStep** (energy): Could theoretically power the LEDs from walking
- **Smart Pillbox** (health): Same "remind and support" philosophy
- **Share-Your-Light** (community): Same Python language turning cold tech into warm support

## Lessons Learned

1. Conductive thread is amazing but fragile - keep runs short
2. Snap fasteners are the key to real wearable design
3. Silicone potting actually works for gentle wash cycles
4. Students care more about the message than the tech
5. CircuitPython's drag-and-drop model removes the biggest barrier to entry
6. Dark fabric makes all the difference for LED visibility
7. 3xAAA batteries last about 4 hours at default brightness
