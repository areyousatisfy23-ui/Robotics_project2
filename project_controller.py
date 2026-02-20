#!/usr/bin/env python
import rospy
from geometry_msgs.msg import Twist
import time

def move_robot():
    # Initialize the ROS node [cite: 8, 11]
    rospy.init_node('lab4_jetauto_control', anonymous=True)
    
    # Create a publisher to control the JetAuto [cite: 56]
    pub = rospy.Publisher('/jetauto_controller/cmd_vel', Twist, queue_size=10)
    
    # Requirement: Wait for user input before starting [cite: 53]
    input("Press Enter to start the square pattern...")

    # Requirement: Repeat the pattern twice [cite: 47]
    for i in range(2):
        print(f"Starting Loop {i+1}")
        move = Twist()

        # 1. Move forward from (0,0,0) to (1,0,0) [cite: 40]
        print("Step 1: Moving Forward")
        move.linear.x = 0.2
        move.linear.y = 0
        move.angular.z = 0
        pub.publish(move)
        time.sleep(5) 

        # 2. Move sideways left from (1,0,0) to (1,1,0) [cite: 41]
        print("Step 2: Moving Sideways Left (Strafe)")
        move.linear.x = 0
        move.linear.y = 0.2
        pub.publish(move)
        time.sleep(5)

        # 3. Turn clockwise from (1,1,0) to (1,1,-90) [cite: 43]
        print("Step 3: Turning Clockwise")
        move.linear.y = 0
        move.angular.z = -0.314 
        pub.publish(move)
        time.sleep(5)

        # 4. Move sideways right from (1,1,-90) to (0,1,-90) [cite: 44]
        print("Step 4: Moving Sideways Right (Strafe)")
        move.angular.z = 0
        move.linear.y = -0.2
        pub.publish(move)
        time.sleep(5)

        # 5. Move forward to return to (0,0,0) [cite: 45, 46]
        print("Step 5: Returning to Start")
        move.linear.y = 0
        move.linear.x = 0.2
        pub.publish(move)
        time.sleep(5)

        # Stop the robot momentarily between loops
        pub.publish(Twist())
        time.sleep(1)

    print("Pattern completed twice.")

if __name__ == '__main__':
    try:
        move_robot()
    except rospy.ROSInterruptException:
        pass
