# Share-Your-Light

A wearable tech garment that scrolls messages of community support on a flexible LED matrix. Built in 2018 as a bridge between the hardware projects (PowerStep, Smart Pillbox) and something more human.

## What It Does

An 8x32 NeoPixel matrix sewn into a dark shirt scrolls messages like "WE LIFT AS WE CLIMB" and "YOU ARE NOT ALONE." The Circuit Playground Express brain auto-adjusts brightness based on ambient light - brighter in the dark so the message carries further during evening community walks.

## Why Wearable

The tech is secondary to the message. The point isn't "look at this cool LED thing" - it's "you matter, and someone took the time to build something that says so."

The 2018 insight was that all the electronics projects up to this point (energy harvesting, health monitoring) were solving technical problems. This one tries to solve a human one.

## Key Design: The Laundry Day Protocol

The biggest mistake in early wearable tech was sewing electronics permanently into fabric. This project uses **modular snap disconnects** so the brain and battery pop off for washing:

1. **Snap Fasteners** connect the CPX to conductive thread traces
2. **Silicone Potting** waterproofs the LED matrix solder joints
3. **Conductive Thread** replaces wires (sewn into the fabric)

Washing: Cold water, delicate cycle, hang dry. Never tumble dry - heat destroys conductive thread.

## Hardware

- Adafruit Circuit Playground Express (CPX)
- 8x32 Flexible NeoPixel Matrix (256 LEDs)
- Stainless steel conductive thread
- Metal snap fasteners (5 connections)
- 3xAAA battery pack with JST connector
- Clear silicone sealant for waterproofing

Total cost per garment: ~$85

## Software

CircuitPython 3.x. The CPX shows up as a USB drive (SHARELIGHT). Just drag `code.py` onto it. No IDE, no compiling, no uploading. Students can edit their own messages in any text editor.

```
code.py          Main program - message cycling and auto-brightness
animations.py    LED animation helpers (scrolling text, breathing, pulse)
boot.py          Renames the USB drive to SHARELIGHT
```

## The Messages

Default messages that scroll on the matrix:
- "WE LIFT AS WE CLIMB"
- "YOU ARE NOT ALONE"
- "LIGHT THE WAY FORWARD"
- "STRONGER TOGETHER"

Students customize their own. Some of the best ones from class:
- "I SEE YOU"
- "REST IS PRODUCTIVE"
- "ASK FOR HELP"
- "YOUR VOICE MATTERS"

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

