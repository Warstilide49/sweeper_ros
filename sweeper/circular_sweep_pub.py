import math
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState


class CircularSweepPublisher(Node):
    def __init__(self):
        super().__init__('circular_sweep_publisher')

        self.publisher_ = self.create_publisher(JointState, 'joint_states', 10) # 10 is the queue size mate

        # motion parameters (hardcode for now, will become action goal fields later)
        self.amplitude = 0.3        # radians
        self.angular_speed = 1.0    

        self.theta = 0.0
        self.dt = 0.02              # 50 Hz publish rate

        self.timer = self.create_timer(self.dt, self.timer_callback)

    def timer_callback(self):
        self.theta += self.angular_speed * self.dt

        angle_x = self.amplitude * math.cos(self.theta)
        angle_y = self.amplitude * math.sin(self.theta)

        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = ['u_joint_x', 'u_joint_y']
        msg.position = [angle_x, angle_y]

        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = CircularSweepPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
