import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


PACKAGE_SHARE = get_package_share_directory('livox_ros2_driver')
DEFAULT_CONFIG = os.path.join(
    PACKAGE_SHARE, 'config', 'livox_lidar_config.json')


COMMON_PARAMETERS = {
    'xfer_format': 0,       # PointCloud2
    'multi_topic': 0,       # One lidar per driver node; use the shared topic
    'data_src': 0,          # Raw lidar
    'publish_freq': 10.0,
    'output_data_type': 0,
    'publish_imu_tf_static': True,
    'publish_imu_pose': False,
    'imu_extrinsics_config': '',
    'lvx_file_path': '/home/livox/livox_test.lvx',
    'user_config_path': LaunchConfiguration('user_config_path'),
}


def make_driver(side, lidar_frame, imu_frame, broadcast_code):
    parameters = [
        COMMON_PARAMETERS,
        {
            'lidar_frame_id': lidar_frame,
            'imu_frame_id': imu_frame,
            'cmdline_input_bd_code': broadcast_code,
        },
    ]
    return Node(
        package='livox_ros2_driver',
        executable='livox_ros2_driver_node',
        namespace=side,
        name=f'livox_driver',
        output='screen',
        parameters=parameters,
    )


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            'user_config_path',
            default_value=DEFAULT_CONFIG,
            description='Livox driver JSON configuration file'),
        DeclareLaunchArgument(
            'left_broadcast_code',
            default_value='3JEDJAV00100711',
            description='Broadcast code of the left lidar'),
        DeclareLaunchArgument(
            'right_broadcast_code',
            default_value='3JEDJAV00100511',
            description='Broadcast code of the right lidar'),
        make_driver(
            'left', 'left_lidar_frame', 'left_imu_frame',
            LaunchConfiguration('left_broadcast_code')),
        make_driver(
            'right', 'right_lidar_frame', 'right_imu_frame',
            LaunchConfiguration('right_broadcast_code')),
    ])
