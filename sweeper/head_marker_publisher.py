import rclpy
from rclpy.node import Node
from visualization_msgs.msg import Marker


class HeadMarkerPublisher(Node):
    def __init__(self):
        super().__init__('head_marker_publisher')

        self.declare_parameter('color_r', 0.1)
        self.declare_parameter('color_g', 0.9)
        self.declare_parameter('color_b', 0.1)

        self.publisher_ = self.create_publisher(Marker, 'head_marker', 10)
        self.timer = self.create_timer(0.1, self.timer_callback) 

    def timer_callback(self):
        r = self.get_parameter('color_r').get_parameter_value().double_value
        g = self.get_parameter('color_g').get_parameter_value().double_value
        b = self.get_parameter('color_b').get_parameter_value().double_value

        marker = Marker()
        marker.header.frame_id = 'sweeper_head_link'   
        marker.header.stamp = self.get_clock().now().to_msg()
        marker.ns = 'sweeper_head'
        marker.id = 0
        marker.type = Marker.CUBE
        marker.action = Marker.ADD
        marker.pose.position.z = -0.03   
        marker.pose.orientation.w = 1.0
        marker.scale.x = 0.31   
        marker.scale.y = 0.09
        marker.scale.z = 0.012
        marker.color.r = r
        marker.color.g = g
        marker.color.b = b
        marker.color.a = 0.8

        self.publisher_.publish(marker)


def main(args=None):
    rclpy.init(args=args)
    node = HeadMarkerPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
