from gpiozero import Motor
from time import sleep

# Left motor
left_motor = Motor(forward=17, backward=27, enable=12)

# Right motor
right_motor = Motor(forward=22, backward=23, enable=13)

def stop():
    left_motor.stop()
    right_motor.stop()

try:
    print("Starting motor test...")
    sleep(2)

    print("Moving Forward")
    left_motor.forward(0.8)
    right_motor.forward(0.8)
    sleep(3)

    stop()
    sleep(2)

    print("Moving Backward")
    left_motor.backward(0.8)
    right_motor.backward(0.8)
    sleep(3)

    stop()
    sleep(2)

    print("Turning Left")
    left_motor.backward(0.8)
    right_motor.forward(0.8)
    sleep(2)

    stop()
    sleep(2)

    print("Turning Right")
    left_motor.forward(0.8)
    right_motor.backward(0.8)
    sleep(2)

    stop()
    print("Motor test completed!")

except KeyboardInterrupt:
    print("Test interrupted")

finally:
    stop()
    left_motor.close()
    right_motor.close()
