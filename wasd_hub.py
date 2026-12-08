"""Run on the SPIKE Prime and accept single-byte drive commands."""

from uselect import POLLIN, poll
from usys import stdin

from pybricks.parameters import Direction, Port
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.tools import StopWatch, wait

left_motor = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_motor = Motor(Port.E, Direction.CLOCKWISE)
drive = DriveBase(left_motor, right_motor, 56, 150)

motions = {
    b"w": (100, 0),
    b"s": (-100, 0),
    b"a": (0, -60),
    b"d": (0, 60),
}
incoming = poll()
incoming.register(stdin, POLLIN)
motion_timer = StopWatch()
link_timer = StopWatch()
moving = False

print("WASD ready")
try:
    while link_timer.time() < 3000:
        if moving and motion_timer.time() >= 300:
            drive.brake()
            moving = False

        if incoming.poll(0):
            command = stdin.buffer.read(1)
            if command == b"q":
                break
            if command in motions:
                drive.drive(*motions[command])
                motion_timer.reset()
                moving = True
                link_timer.reset()
            elif command == b" ":
                drive.brake()
                moving = False
                link_timer.reset()
            elif command == b".":
                link_timer.reset()

        wait(10)
finally:
    drive.brake()
print("WASD stopped")
