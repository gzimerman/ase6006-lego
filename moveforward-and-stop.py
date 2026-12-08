from pybricks.hubs import PrimeHub
from pybricks.iodevices import XboxController
from pybricks.parameters import Button, Direction, Port
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase

# Set up.
prime_hub = PrimeHub()
controller = XboxController()
motor = Motor(Port.A, Direction.COUNTERCLOCKWISE)
motor_2 = Motor(Port.E, Direction.CLOCKWISE)
bossman = DriveBase(motor, motor_2, 56, 150)


# The main program starts here.
print('Hello, Pybricks!', 'abc')
controller.rumble(100, 200)
while prime_hub.imu.ready():
    if Button.UP in controller.buttons.pressed():
        bossman.drive(100, 0)
    elif Button.DOWN in controller.buttons.pressed():
        bossman.drive(0, 0)
    elif Button.LEFT in controller.buttons.pressed():
        motor.track_target(90)
    else:
        pass
