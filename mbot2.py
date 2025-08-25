# lcm to ros bridge

#!/usr/bin/env python3

import rospy
import lcm
from mbot_lcm_msgs.mbot_pose_t import mbot_pose_t
from geometry_msgs.msg import Pose2D

class PoseBridge:
    def __init__(self):
        rospy.init_node("lcm_pose_bridge")
        self.pub = rospy.Publisher("/mbot/pose", Pose2D, queue_size=10)
        self.lc = lcm.LCM()
        self.lc.subscribe("MBOT_POSE", self.callback)

    def callback(self, channel, data):
        msg = mbot_pose_t.decode(data)
        ros_msg = Pose2D()
        ros_msg.x = msg.x
        ros_msg.y = msg.y
        ros_msg.theta = msg.theta
        self.pub.publish(ros_msg)

    def spin(self):
        while not rospy.is_shutdown():
            self.lc.handle()

if __name__ == "__main__":
    PoseBridge().spin()