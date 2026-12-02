import os
import sys
import time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # allow running this file directly
import config

from xarm.wrapper import XArmAPI
from libraries.xarm_support.xarm_support import moveToJointAngles, home_joint_angles, gripper_open, gripper_close, gripper_stop

#idea:
#Store info about

class Pickstax:
    #xyz rpy
    origin_mm:list

    row_offset_mm:float
    col_offset_mm:float
    clear_plane_height_mm:float

    pick_certainty_wait_s:float=0.5
    pick_acutation_wait_s:float=3 

    robot:XArmAPI
    

    def __init__(self, origin_mm:list,row_offset_mm:float,col_offset_mm:float,clear_plane_height_mm:float,robot:XArmAPI):
        self.origin_mm = origin_mm
        self.row_offset_mm = row_offset_mm
        self.col_offset_mm = col_offset_mm
        self.clear_plane_height_mm = clear_plane_height_mm
        self.robot = robot

    def pick(self):
        gripper_open(self.robot)
        self.robot.set_position(z=self.origin_mm[2])
        time.sleep(self.pick_certainty_wait_s)
        gripper_close(self.robot)
        time.sleep(self.pick_acutation_wait_s)
        self.robot.set_position(z=self.clear_plane_height_mm)

    def get_block(self, row:int,column:int):
        x:float = self.origin_mm[0] + row * self.row_offset_mm
        y:float = self.origin_mm[1] + column * self.col_offset_mm
        self.robot.set_position(x=x,y=y,roll=self.origin_mm[3],pitch=self.origin_mm[4],yaw=self.origin_mm[5])
        self.pick()

        

