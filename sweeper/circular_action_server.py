import math
import time

import rclpy
from rclpy.action import ActionServer
from rclpy.node import Node
from sensor_msgs.msg import JointState

from sweeper_interfaces.action import CircularSweep


class CircularSweepActionServer(Node):
    def __init__(self):
        super().__init__('circular_sweep_action_server')

        self.joint_pub = self.create_publisher(JointState, 'joint_states', 10)

        self._action_server = ActionServer(
            self,
            CircularSweep,
            'circular_sweep',
            self.execute_callback
        )

    def execute_callback(self, goal_handle):
        goal = goal_handle.request
        self.get_logger().info(
            f'Executing goal: amp={goal.circular_amplitude}, '
            f'circ_speed={goal.circular_speed}, '
            f'trans_dist={goal.translation_distance}, '
            f'trans_period={goal.translation_period}, '
            f'duration={goal.duration}'
        )

        feedback_msg = CircularSweep.Feedback()

        theta = 0.0
        phi = 0.0
        dt = 0.02  # 50 Hz internal loop
        elapsed = 0.0

        while elapsed < goal.duration:
            if not goal_handle.is_active:
                self.get_logger().info('Goal aborted/cancelled externally')
                result = CircularSweep.Result()
                result.success = False
                result.message = 'Goal was cancelled'
                result.total_time_elapsed = elapsed
                return result

            theta += goal.circular_speed * dt
            phi += (2 * math.pi / goal.translation_period) * dt

            angle_x = goal.circular_amplitude * math.cos(theta)
            angle_y = goal.circular_amplitude * math.sin(theta)
            prism_pos = (goal.translation_distance / 2.0) * math.sin(phi)

            js = JointState()
            js.header.stamp = self.get_clock().now().to_msg()
            js.name = ['handle_prism', 'u_joint_x', 'u_joint_y']
            js.position = [prism_pos, angle_x, angle_y]
            self.joint_pub.publish(js)

            feedback_msg.progress = elapsed / goal.duration
            feedback_msg.current_theta = theta
            feedback_msg.current_prism_pos = prism_pos
            goal_handle.publish_feedback(feedback_msg)

            time.sleep(dt)
            elapsed += dt

        goal_handle.succeed()

        result = CircularSweep.Result()
        result.success = True
        result.message = 'Sweep completed successfully'
        result.total_time_elapsed = elapsed
        return result


def main(args=None):
    rclpy.init(args=args)
    node = CircularSweepActionServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
