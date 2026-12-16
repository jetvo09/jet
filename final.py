from gpiozero import DistanceSensor, LED
from signal import pause

THRESHOLD_M = 0.30  

sensor = DistanceSensor(echo=24, trigger=23, max_distance=2, threshold_distance=THRESHOLD_M)
led = LED(27)

sensor.when_in_range = led.on
sensor.when_out_of_range = led.off

print(f"Distance sensor active (threshold: {THRESHOLD_M * 100:.0f} cm). Press Ctrl+C to exit.")
try:
    pause()
except KeyboardInterrupt:
    print("\nExiting.")