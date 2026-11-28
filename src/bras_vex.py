"""Séquence de saisie et de dépose du bras robotique VEX (VEXcode, Python).

À exécuter sur le Brain VEX. Le bras reçoit la position de l'objet détecté,
descend, ferme la pince, remonte, pivote vers le robot mobile, puis dépose l'objet.
"""
from vex import *

brain = Brain()
arm_motor1 = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)
arm_motor2 = Motor(Ports.PORT2, GearSetting.RATIO_18_1, True)
claw_motor = Motor(Ports.PORT3, GearSetting.RATIO_18_1, False)
base_motor_left = Motor(Ports.PORT4, GearSetting.RATIO_18_1, False)
base_motor_right = Motor(Ports.PORT5, GearSetting.RATIO_18_1, True)

POSITION_ROBOT_MOBILE = 200   # degrés
BRAS_BAS, BRAS_HAUT = 90, 0   # degrés
PINCE_FERMEE, PINCE_OUVERTE = 100, 0


def lever_bras(angle):
    arm_motor1.spin_to_position(angle, DEGREES, False)
    arm_motor2.spin_to_position(angle, DEGREES, True)


def grab_and_place_object(x, y):
    # 1. aller au-dessus de l'objet
    base_motor_left.spin_to_position(x, DEGREES, False)
    base_motor_right.spin_to_position(y, DEGREES, True)
    # 2. descendre et fermer la pince
    lever_bras(BRAS_BAS)
    claw_motor.spin_to_position(PINCE_FERMEE, DEGREES, True)
    # 3. remonter
    lever_bras(BRAS_HAUT)
    # 4. pivoter vers le robot mobile
    base_motor_left.spin_to_position(POSITION_ROBOT_MOBILE, DEGREES, False)
    base_motor_right.spin_to_position(POSITION_ROBOT_MOBILE, DEGREES, True)
    # 5. descendre et ouvrir la pince
    lever_bras(BRAS_BAS)
    claw_motor.spin_to_position(PINCE_OUVERTE, DEGREES, True)
    # 6. remonter
    lever_bras(BRAS_HAUT)
