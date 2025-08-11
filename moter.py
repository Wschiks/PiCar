import RPi.GPIO as GPIO
import time

ESC_PIN = 16
SERVO_PIN = 26

GPIO.setmode(GPIO.BCM)
GPIO.setup(ESC_PIN, GPIO.OUT)
GPIO.setup(SERVO_PIN, GPIO.OUT)

esc_pwm = GPIO.PWM(ESC_PIN, 50)
servo_pwm = GPIO.PWM(SERVO_PIN, 50)

def calibrate_esc():
    print("ESC calibratie start")
    esc_pwm.start(10)  # max throttle
    time.sleep(2)
    esc_pwm.ChangeDutyCycle(5)  # min throttle
    time.sleep(2)
    print("ESC calibratie klaar")

def cleanup():
    esc_pwm.stop()
    servo_pwm.stop()
    GPIO.cleanup()

try:
    calibrate_esc()

    servo_pwm.start(7.5)  # neutraal servo
    esc_pwm.ChangeDutyCycle(5)  # neutraal ESC
    print("Motor vooruit")
    esc_pwm.ChangeDutyCycle(7)  # vooruit
    time.sleep(2)

    print("Motor gestopt")
    esc_pwm.ChangeDutyCycle(5)  # stop
    time.sleep(1)

except KeyboardInterrupt:
    pass

finally:
    cleanup()