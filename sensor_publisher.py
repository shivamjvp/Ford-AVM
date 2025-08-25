#publish sensor data 

#!/usr/bin/env python3

import rospy
import serial
from std_msgs.msg import Float32

def main():
    rospy.init_node('mbot_proximity_publisher')

    # ROS topics
    front_pub = rospy.Publisher('/mbot/proximity/front', Float32, queue_size=10)
    rear_pub = rospy.Publisher('/mbot/proximity/rear', Float32, queue_size=10)
    ir_pub = rospy.Publisher('/mbot/proximity/ir', Float32, queue_size=10)

    # Serial setup (USB connection to Pico)
    try:
        ser = serial.Serial('/dev/mbot_tty', 115200, timeout=1)
    except Exception as e:
        rospy.logerr(f"Failed to open serial port: {e}")
        return

    rate = rospy.Rate(10)  # 10 Hz loop

    while not rospy.is_shutdown():
        try:
            line = ser.readline().decode('utf-8').strip()
            # Expected format: "FRONT:0.24,REAR:0.30,IR:0.08"
            parts = dict(p.strip().split(":") for p in line.split(","))
            if 'FRONT' in parts:
                front_pub.publish(float(parts['FRONT']))
            if 'REAR' in parts:
                rear_pub.publish(float(parts['REAR']))
            if 'IR' in parts:
                ir_pub.publish(float(parts['IR']))
        except Exception as e:
            rospy.logwarn(f"Parse error: {e}")
        rate.sleep()

if __name__ == '__main__':
    main()