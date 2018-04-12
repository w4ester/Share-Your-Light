"""
Share-Your-Light boot configuration.

This runs before code.py on every power-up.
We use it to set the USB drive name so it's
easy to find in Finder/Explorer.

CircuitPython 3.x boot sequence:
  1. boot.py runs (this file)
  2. CIRCUITPY drive mounts
  3. code.py runs (main program)
"""

import storage

storage.remount("/", readonly=False)

# Name the USB drive so you can find it easily
# Shows up as "SHARELIGHT" instead of "CIRCUITPY"
m = storage.getmount("/")
m.label = "SHARELIGHT"
