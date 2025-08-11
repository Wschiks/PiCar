import RPi.GPIO as GPIO
import time

ESC_PIN = 16
SERVO_PIN = 26

GPIO.setmode(GPIO.BCM)
GPIO.setup(ESC_PIN, GPIO.OUT)
GPIO.setup(SERVO_PIN, GPIO.OUT)

esc_pwm = GPIO.PWM(ESC_PIN, 50)
servo_pwm = GPIO.PWM(SERVO_PIN, 50)

def arm_esc():
    print("ESC arming start")
    esc_pwm.ChangeDutyCycle(0)
    time.sleep(1)
    esc_pwm.ChangeDutyCycle(10)
    time.sleep(2)
    esc_pwm.ChangeDutyCycle(5)
    time.sleep(2)
    print("ESC arming klaar")

def calibrate_esc():
    print("ESC calibratie start")
    esc_pwm.ChangeDutyCycle(10)
    time.sleep(2)
    esc_pwm.ChangeDutyCycle(5)
    time.sleep(2)
    print("ESC calibratie klaar")

def cleanup():
    esc_pwm.stop()
    servo_pwm.stop()
    GPIO.cleanup()

try:
    esc_pwm.start(0)
    servo_pwm.start(7.5)
    time.sleep(1)

    arm_esc()
    calibrate_esc()

    while True:
        print("Motor vooruit")
        esc_pwm.ChangeDutyCycle(7)
        time.sleep(1)

        print("Sturen links")
        servo_pwm.ChangeDutyCycle(5)
        time.sleep(1)

        print("Sturen rechts")
        servo_pwm.ChangeDutyCycle(10)
        time.sleep(1)

        print("Terug naar midden")
        servo_pwm.ChangeDutyCycle(7.5)
        time.sleep(1)

        print("Motor gestopt")
        esc_pwm.ChangeDutyCycle(5)
        time.sleep(2)

except KeyboardInterrupt:
    pass

finally:
    cleanup()
