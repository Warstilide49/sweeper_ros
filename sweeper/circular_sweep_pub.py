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

        self.translation_dist = 2
        self.translation_period = 4.0
        self.phi = 0.0

        self.timer = self.create_timer(self.dt, self.timer_callback)

    def timer_callback(self):
        self.theta += self.angular_speed * self.dt
        self.phi += (2 * math.pi / self.translation_period) * self.dt

        angle_x = self.amplitude * math.cos(self.theta)
        angle_y = self.amplitude * math.sin(self.theta)
        prism_pos = self.translation_dist / 2.0 * math.sin(self.phi)

        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = ['u_joint_x', 'u_joint_y', 'handle_prism']
        msg.position = [angle_x, angle_y, prism_pos]

        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = CircularSweepPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
