#goal reached 

#!/usr/bin/env python3

import rospy
import lcm
from std_msgs.msg import Bool
from mbot_lcm_msgs.goal_status_t import goal_status_t  # You must define this LCM message

class GoalStatusBridge:
    def __init__(self):
        rospy.init_node("lcm_goal_status_bridge")
        self.pub = rospy.Publisher("/mbot/goal_status", Bool, queue_size=10)
        self.lc = lcm.LCM()
        self.lc.subscribe("MBOT_GOAL_STATUS", self.callback)

    def callback(self, channel, data):
        msg = goal_status_t.decode(data)
        self.pub.publish(msg.reached)  # Assuming `reached` is a bool

    def spin(self):
        while not rospy.is_shutdown():
            self.lc.handle()

if __name__ == "__main__":
    GoalStatusBridge().spin()