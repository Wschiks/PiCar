from pyPS4Controller.controller import Controller
import RPi.GPIO as GPIO
import time

ESC_PIN = 16 #blauw
SERVO_PIN = 26 # paars

power = 0

R2_is_pressed = False
L2_is_pressed = False

R2_speed = 0
L2_speed = 0
speed = 0


class MyController(Controller):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def on_x_press(self):
        global power
        power = 1 if power == 0 else 0
        print("X button pressed " + str(power))

    def on_x_release(self):
        print("X button released")

    def on_circle_press(self):
        print("Circle button pressed")

    def on_circle_release(self):
        print("Circle button released")

    def on_R2_press(self, value):
        global R2_is_pressed, R2_speed, speed
        R2_is_pressed = True
        R2_speed = round((value + 32767) * 90 / 65534)
        R2_speed = max(0, min(90, R2_speed))
        print(f"R2 pressed: {R2_speed}")
        if R2_speed == 0:
            R2_is_pressed = False
        self.speed_calculation()

    def on_L2_press(self, value):
        global L2_is_pressed, L2_speed, speed
        L2_is_pressed = True
        L2_speed = round((value + 32767) * 90 / 65534)
        L2_speed = max(0, min(90, L2_speed))
        print(f"L2 pressed: {L2_speed}")
        if L2_speed == 0:
            L2_is_pressed = False
        self.speed_calculation()

    def speed_calculation(self):
        global speed
        if R2_is_pressed and L2_is_pressed:
            speed = R2_speed - L2_speed
        elif R2_is_pressed:
            speed = R2_speed
        else:
            speed = 0
        if speed < 0:
            speed = 0    
        print(f"Car speed: {speed}")

    def on_L3_left(self, value):
        self.handle_L3(value, 'left')

    def on_L3_right(self, value):
        self.handle_L3(value, 'right')

    def handle_L3(self, value, direction):
        deadzone = 5000
        if abs(value) < deadzone:
            norm = 50
        else:
            norm = round((value + 32767) * 100 / 65534)
            norm = max(0, min(100, norm))
            print(f"L3 {direction}: {norm}")

    def on_L3_up(self, value): pass
    def on_L3_down(self, value): pass
    def on_R3_left(self, value): pass
    def on_R3_right(self, value): pass
    def on_R3_up(self, value): pass
    def on_R3_down(self, value): pass
    def on_L3_y_at_rest(self): pass
    def on_L3_x_at_rest(self): pass
    def on_R3_y_at_rest(self): pass
    def on_R3_x_at_rest(self): pass


controller = MyController(interface="/dev/input/js0", connecting_using_ds4drv=False)
controller.listen()
