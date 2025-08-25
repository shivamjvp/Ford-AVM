#subscribe to ros topic and publish to lcm topic

#!/usr/bin/env python3

import rospy
from geometry_msgs.msg import Twist

# Placeholder functions to implement motor control logic
def set_motor_speeds(left_speed, right_speed):
    # Replace with your actual motor driver code
    rospy.loginfo(f"Setting motors: left = {left_speed:.2f}, right = {right_speed:.2f}")

def stop_motors():
    set_motor_speeds(0, 0)

def cmd_vel_callback(msg):
    linear = msg.linear.x      # Forward/backward speed
    angular = msg.angular.z    # Turning speed

    # Assuming a simple differential drive model
    wheel_base = 0.15  # distance between wheels (meters), tune this
    left_speed = linear - (angular * wheel_base / 2.0)
    right_speed = linear + (angular * wheel_base / 2.0)

    set_motor_speeds(left_speed, right_speed)

def main():
    rospy.init_node('mbot_cmd_vel_listener')

    rospy.Subscriber('/cmd_vel', Twist, cmd_vel_callback)
    rospy.on_shutdown(stop_motors)

    rospy.loginfo("Listening to /cmd_vel for velocity commands...")
    rospy.spin()

if __name__ == '__main__':
    main()