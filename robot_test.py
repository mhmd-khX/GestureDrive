from gpiozero import DistanceSensor
from time import sleep

# Front ultrasonic sensor
front_sensor = DistanceSensor(
    echo=25,
    trigger=24,
    max_distance=2
)

# Rear ultrasonic sensor
rear_sensor = DistanceSensor(
    echo=6,
    trigger=5,
    max_distance=2
)

try:
    print("Ultrasonic sensor test started")

    while True:
        front_distance = front_sensor.distance * 100
        rear_distance = rear_sensor.distance * 100

        print("--------------------------")
        print(f"Front Sensor: {front_distance:.1f} cm")
        print(f"Rear Sensor: {rear_distance:.1f} cm")

        sleep(1)

except KeyboardInterrupt:
    print("Ultrasonic test stopped")

finally:
    front_sensor.close()
    rear_sensor.close()
