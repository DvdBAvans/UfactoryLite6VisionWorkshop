import os
import sys
import time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # allow running this file directly
import config
from Pickstax import Pickstax

from xarm.wrapper import XArmAPI
from libraries.xarm_support.xarm_support import moveToJointAngles, home_joint_angles, gripper_open, gripper_close, gripper_stop

robot_ip = config.ROBOT_IP  # IP-adres aanpassen in workspace/config.py

SPEED = 50  # mm/s, keep low for a demo
GRIPPERACTUATIONTIME = 1 #seconds
GRIPPERCERTAINTYTIME = 0.5 #seconds (time from the end of the last move to the start of the pickup command)


def check(code, action):
    if code != 0:
        raise RuntimeError(f"{action} failed, code: {code}, error_code: {robot.error_code}, warn_code: {robot.warn_code}")


def print_position():
    code, position = robot.get_position()
    check(code, "Reading position")
    print("   Position:", [round(value, 1) for value in position])


def main():
    global robot
    robot = XArmAPI(robot_ip)
    robot.connect()

    try:
        robot.clean_error()
        robot.motion_enable(True)
        robot.set_mode(0)
        robot.set_state(0)

        print("Start: joint angles to home")
        moveToJointAngles(robot, home_joint_angles)

        gripper_open(robot)
        #clear
        # ORIGIN robot.set_position(x=266, y=-105, z=80, roll=180,pitch=0,yaw=90)
        robot.set_position(x=266, y=-105, z=120, roll=180,pitch=0,yaw=90)
        pickstax = Pickstax([266,-105,80,180,0,90],20,30,120,robot)

        pickstax.get_block(0,0)
        pickstax.get_block(1,3)

        #X=266.83, Y=-102.76, Z=81.04, roll=-179.71, pitch=0.95, yaw=87.25

    finally:
        gripper_stop(robot)
        moveToJointAngles(robot, home_joint_angles)
        robot.disconnect()


if __name__ == "__main__":
    main()
