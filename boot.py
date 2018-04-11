# Rename USB drive to SHARELIGHT
import storage
storage.remount("/", readonly=False)
m = storage.getmount("/")
m.label = "SHARELIGHT"
