import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    pkg_share = get_package_share_directory('sweeper')
    xacro_file = os.path.join(pkg_share, 'urdf', 'sweeper.urdf.xacro')
    default_rviz_config = os.path.join(pkg_share, 'rviz', 'config.rviz')

    robot_description = Command(['xacro ', xacro_file])

    rviz_config_arg = DeclareLaunchArgument(
        'rviz_config',
        default_value=default_rviz_config,
        description='Full path to the rviz config file to use'
    )

    return LaunchDescription([
        rviz_config_arg,
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': robot_description}]
        ),
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
        ),
#        Node(
#            package='sweeper',
#            executable='circular_sweep_publisher',
#        ),
        Node(
            package='rviz2',
            executable='rviz2',
            arguments=["-d", LaunchConfiguration('rviz_config')]
        ),
    ])
