from pyPS4Controller.controller import Controller
import RPi.GPIO as GPIO
import time

SERVO_PIN = 26 #paars


GPIO.setmode(GPIO.BCM)
GPIO.setup(SERVO_PIN, GPIO.OUT)

servo_pwm = GPIO.PWM(SERVO_PIN, 50)
servo_pwm.start(7.5)  # middenstand

power = 0

R2_is_pressed = False
L2_is_pressed = False

R2_speed = 0
L2_speed = 0
speed = 0



class MyController(Controller):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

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
            steernorm = norm / 20 + 5
            servo_pwm.ChangeDutyCycle(steernorm)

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
