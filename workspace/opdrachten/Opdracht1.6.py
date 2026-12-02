import os
import sys
import time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # allow running this file directly
import config

from xarm.wrapper import XArmAPI
from libraries.xarm_support.xarm_support import moveToJointAngles, home_joint_angles, gripper_open, gripper_close, gripper_stop

robot_ip = config.ROBOT_IP  # IP-adres aanpassen in workspace/config.py

SPEED = 50  # mm/s, keep low for a demo
GRIPPERACTUATIONTIME = 1 #seconds
GRIPPERCERTAINTYTIME = 0.5 #seconds (time from the end of the last move to the start of the pickup command)

#time for THE WALL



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
        robot.set_position(x=325.40, y=62.63, z=120, roll=179.91,pitch=-4.05,yaw=-27.14)
        #approach
        robot.set_position(z=80, speed=25)
        time.sleep(GRIPPERCERTAINTYTIME)
        gripper_close(robot)
        time.sleep(GRIPPERACTUATIONTIME)
        #clear
        robot.set_position(z=120)

        robot.set_position(x=225.40, y=62.63, z=120, roll=179.91,pitch=0,yaw=0)
        #approach
        robot.set_position(z=80)
        time.sleep(GRIPPERCERTAINTYTIME)
        gripper_open(robot)
        time.sleep(GRIPPERACTUATIONTIME)
        #clear
        robot.set_position(z=120)
        #home
        moveToJointAngles(robot, home_joint_angles)

        #X=325.40, Y=62.63, Z=80.17, roll=179.35, pitch=-1.64, yaw=-28.10

    finally:
        gripper_stop(robot)
        robot.disconnect()


if __name__ == "__main__":
    main()
