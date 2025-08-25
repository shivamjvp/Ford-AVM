#ros to lcm bridge

#!/usr/bin/env python3

import rospy
import lcm
import time
from geometry_msgs.msg import Twist
from mbot_lcm_msgs.twist2D_t import twist2D_t  # Confirm this message type exists

class CmdVelBridge:
    def __init__(self):
        rospy.init_node('ros_to_lcm_cmd_vel_bridge')
        self.lc = lcm.LCM()
        rospy.Subscriber('/cmd_vel', Twist, self.cmd_vel_callback)
        rospy.loginfo("ROS → LCM cmd_vel bridge started.")

    def cmd_vel_callback(self, msg):
        lcm_msg = twist2D_t()
        lcm_msg.utime = int(time.time() * 1e6)
        lcm_msg.linear_velocity = msg.linear.x
        lcm_msg.angular_velocity = msg.angular.z
        self.lc.publish("MBOT_VEL", lcm_msg.encode())

    def spin(self):
        rospy.spin()

if __name__ == '__main__':
    bridge = CmdVelBridge()
    bridge.spin()