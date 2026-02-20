#!/usr/bin/env python3


import math
import rospy
from geometry_msgs.msg import Twist


def publish_twist(pub, vx=0.0, vy=0.0, wz=0.0):
    msg = Twist()
    msg.linear.x = vx
    msg.linear.y = vy
    msg.linear.z = 0.0
    msg.angular.x = 0.0
    msg.angular.y = 0.0
    msg.angular.z = wz
    pub.publish(msg)


def run_for_seconds(pub, seconds, vx=0.0, vy=0.0, wz=0.0, hz=20):
    rate = rospy.Rate(hz)
    start = rospy.Time.now().to_sec()
    while not rospy.is_shutdown():
        now = rospy.Time.now().to_sec()
        if now - start >= seconds:
            break
        publish_twist(pub, vx=vx, vy=vy, wz=wz)
        rate.sleep()
    publish_twist(pub, 0.0, 0.0, 0.0)


def main():
    rospy.init_node("project2_controller", anonymous=False)
    pub = rospy.Publisher("/jetauto_controller/cmd_vel", Twist, queue_size=10)
    rospy.sleep(0.5)

    print("Press Enter to start.")
    try:
        input()
    except Exception:
        pass

    v = 0.20
    side = 0.20
    w = 0.50

    t_1m = 1.0 / v
    t_turn_90 = (math.pi / 2.0) / w

    loops = 2
    for i in range(loops):
        if rospy.is_shutdown():
            break

        print(f"Start Square number {i+1} from {loops}")

        run_for_seconds(pub, t_1m, vx=v,  vy=0.0,  wz=0.0)

        run_for_seconds(pub, t_1m, vx=0.0, vy=side, wz=0.0)

        run_for_seconds(pub, t_turn_90, vx=0.0, vy=0.0, wz=-w)

        run_for_seconds(pub, t_1m, vx=0.0, vy=-side, wz=0.0)

        run_for_seconds(pub, t_1m, vx=v,  vy=0.0,  wz=0.0)
        run_for_seconds(pub, t_turn_90, vx=0.0, vy=0.0, wz=+w)

        rospy.sleep(1.0)

    print("Robot Stopped!!")
    publish_twist(pub, 0.0, 0.0, 0.0)


if __name__ == "__main__":
    main()
