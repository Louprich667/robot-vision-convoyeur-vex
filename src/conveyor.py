"""Commande du moteur du convoyeur par un relais branché sur un Raspberry Pi.

Le relais agit comme un interrupteur : GPIO 17 à l'état haut = tapis en marche,
à l'état bas = tapis arrêté.
"""
import RPi.GPIO as GPIO

CHANNEL = 17  # numérotation BCM


class Conveyor:
    def __init__(self, channel=CHANNEL):
        self.channel = channel
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.channel, GPIO.OUT)

    def turn_on(self):
        GPIO.output(self.channel, GPIO.HIGH)

    def turn_off(self):
        GPIO.output(self.channel, GPIO.LOW)

    def cleanup(self):
        GPIO.cleanup(self.channel)


if __name__ == "__main__":
    conveyor = Conveyor()
    conveyor.turn_on()
