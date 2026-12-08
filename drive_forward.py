"""Drive the SPIKE Prime forward 20 cm and stop."""

from pybricks.parameters import Direction, Port, Stop
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase

left_motor = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_motor = Motor(Port.E, Direction.CLOCKWISE)
drive_base = DriveBase(left_motor, right_motor, wheel_diameter=56, axle_track=150)

drive_base.settings(straight_speed=100)
drive_base.straight(200, then=Stop.BRAKE)
