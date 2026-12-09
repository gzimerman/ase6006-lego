"""Run on the SPIKE Prime and drive with an Xbox controller."""

from pybricks.hubs import PrimeHub
from pybricks.iodevices import XboxController
from pybricks.parameters import Button, Direction, Color, Port, Icon
from pybricks.robotics import DriveBase
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
controller = XboxController()
left_motor = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_motor = Motor(Port.E, Direction.CLOCKWISE)
arm_motor = Motor(Port.F)
back_motor = Motor(Port.B)
color_sensor = ColorSensor(Port.C)
distance_sensor = UltrasonicSensor(Port.D)
drive = DriveBase(left_motor, right_motor, 56, 150)

beep_timer = StopWatch()
color_timer = StopWatch()

# Speed setting for dpad control (adjustable with bumpers)
dpad_speed = 100
dpad_turn = 60
SPEED_STEP = 25
MAX_SPEED = 300
MIN_SPEED = 25

# Max speed for joystick proportional control
STICK_MAX_SPEED = 200
STICK_MAX_TURN = 120

controller.rumble(100, 200)
print("Xbox ready")

# Track bumper presses so they only trigger once per press
rb_was_pressed = False
lb_was_pressed = False

# distance toggling with color detection
distance_active = False
b_was_pressed = False
icon_timer = StopWatch()
show_icon = False
a_was_pressed = False

# Define custom colors for detection
Color.CYAN = Color(h=186, s=80, v=40)
# Color.BLACK = Color(h=0, s=0, v=10)
color_sensor.detectable_colors([
    Color.RED,
    Color.GREEN,
    Color.BLUE,
    Color.YELLOW,
    Color.WHITE,
    Color.NONE,
])

while hub.imu.ready():
    buttons = controller.buttons.pressed()
    lx, ly = controller.joystick_left()

    # Bumpers adjust dpad speed (one bump per press)
    rb_pressed = Button.RB in buttons
    lb_pressed = Button.LB in buttons

    if rb_pressed and not rb_was_pressed:
        dpad_speed = min(dpad_speed + SPEED_STEP, MAX_SPEED)
        dpad_turn = min(dpad_turn + 15, 180)
        controller.rumble(50, 100)
    if lb_pressed and not lb_was_pressed:
        dpad_speed = max(dpad_speed - SPEED_STEP, MIN_SPEED)
        dpad_turn = max(dpad_turn - 15, 15)
        controller.rumble(50, 100)

    rb_was_pressed = rb_pressed
    lb_was_pressed = lb_pressed

    # Left stick has priority if pushed past deadzone
    if abs(lx) > 10 or abs(ly) > 10:
        # ly is negative when pushed forward, so negate it
        speed = ly * STICK_MAX_SPEED // 100
        turn = lx * STICK_MAX_TURN // 100
        drive.drive(speed, turn)
    # Dpad control at current speed setting
    elif Button.UP in buttons:
        drive.drive(dpad_speed, 0)
    elif Button.DOWN in buttons:
        drive.drive(-dpad_speed, 0)
    elif Button.LEFT in buttons:
        drive.drive(0, -dpad_turn)
    elif Button.RIGHT in buttons:
        drive.drive(0, dpad_turn)
    else:
        drive.brake()

    lt, rt = controller.triggers()
    if rt > 50:
        arm_motor.run(200)
    elif lt > 50:
        arm_motor.run(-200)
    else:
        arm_motor.brake()

        # Y and X control rear motor
    if Button.Y in buttons:
        back_motor.run(200)
    elif Button.X in buttons:
        back_motor.run(-200)
    else:
        back_motor.brake()


    # Distance: beep when close, show on hub display
    # B toggles distance sensing on/off
    b_pressed = Button.B in buttons
    if b_pressed and not b_was_pressed:
        distance_active = not distance_active
        if distance_active:
            hub.speaker.beep(1000, 100)
        else:
            hub.speaker.beep(400, 100)
            # hub.display.off()
    b_was_pressed = b_pressed

    # Distance sensing (only when active)
    if distance_active:
        dist = distance_sensor.distance()
        if show_icon and icon_timer.time() < 1500:
            pass
        else:
            show_icon = False
            # hub.display.number(dist // 10)

        if dist < 300:
            if dist < 150:
                interval = 200
            elif dist < 200:
                interval = 500
            else:
                interval = 1000

            if beep_timer.time() > interval:
                hub.speaker.beep(800, 80)
                beep_timer.reset()

    # A button triggers color scan (independent of distance)
    a_pressed = Button.A in buttons
    if a_pressed and not a_was_pressed:
        print(color_sensor.hsv())
        detected = color_sensor.color()
        hsv = color_sensor.hsv()
        if (1 <= hsv.v <= 5):  # something dark is there, not just empty air
            hub.display.icon(Icon.ARROW_DOWN)
            hub.speaker.beep(330, 200)
            controller.rumble(100, 300)
        # CYAN
        elif (175 <= hsv.h <= 200) & (hsv.v > 10):
            hub.display.icon(Icon.FALSE)
            hub.speaker.beep(1000, 200)
            controller.rumble(100, 300)
        elif detected == Color.RED:
            hub.display.icon(Icon.HEART)
            hub.speaker.beep(660, 200)
            hub.speaker.beep(880, 200)
            controller.rumble(100, 300)
        elif detected == Color.GREEN:
            hub.display.icon(Icon.HAPPY)
            hub.speaker.beep(880, 200)
            controller.rumble(100, 300)
        elif detected == Color.BLUE:
            hub.display.icon(Icon.SAD)
            hub.speaker.beep(440, 200)
            controller.rumble(100, 300)
        elif detected == Color.YELLOW:
            hub.display.icon(Icon.TRUE)
            hub.speaker.beep(550, 200)
            controller.rumble(100, 300)
        elif detected == Color.BLACK:
            hub.display.icon(Icon.ARROW_DOWN)
            hub.speaker.beep(330, 200)
            controller.rumble(100, 300)
        else:
            hub.display.char("?")
            hub.speaker.beep(200, 100)
        icon_timer.reset()
        show_icon = True
    a_was_pressed = a_pressed


    start_pressed = Button.MENU in buttons
    if start_pressed and not start_was_pressed:
        # dun dun dun dunnnnn
        # 🎺 BRR BR-BR BRRRR
        hub.speaker.beep(784, 200)   # G
        wait(50)
        hub.speaker.beep(784, 200)   # G
        wait(50)
        hub.speaker.beep(698, 200)   # F
        wait(50)
        hub.speaker.beep(784, 200)   # G
        wait(200)
        hub.speaker.beep(587, 200)   # D
        wait(200)
        hub.speaker.beep(587, 200)   # D
        wait(50)
        hub.speaker.beep(784, 200)   # G
        wait(50)
        hub.speaker.beep(880, 200)   # A
        wait(50)
        hub.speaker.beep(784, 200)   # G
        wait(50)
        hub.speaker.beep(880, 400)   # A (hold)
    start_was_pressed = start_pressed

    wait(10)