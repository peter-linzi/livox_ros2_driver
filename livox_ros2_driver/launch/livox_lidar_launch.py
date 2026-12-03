import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
import launch

################### user configure parameters for ros2 start ###################
xfer_format   = 0    # 0-Pointcloud2(PointXYZRTL), 1-customized pointcloud format
multi_topic   = 0    # 0-All LiDARs share the same topic, 1-One LiDAR one topic
data_src      = 0    # 0-lidar,1-hub
publish_freq  = 10.0 # freqency of publish,1.0,2.0,5.0,10.0,etc
output_type   = 0
lidar_frame_id = 'livox_lidar_frame'
imu_frame_id   = 'livox_imu_frame'
lvx_file_path = '/home/livox/livox_test.lvx'
cmdline_bd_code = 'livox0000000001'

cur_path = os.path.split(os.path.realpath(__file__))[0] + '/'
cur_config_path = cur_path + '../config'
rviz_config_path = os.path.join(cur_config_path, 'livox_lidar.rviz')
user_config_path = os.path.join(cur_config_path, 'livox_lidar_config.json')
extrinsics_config_path = os.path.join(cur_config_path, 'livox_lidar_imu_extrinsics.json')
################### user configure parameters for ros2 end #####################

livox_ros2_params = [
    {"xfer_format": xfer_format},
    {"multi_topic": multi_topic},
    {"data_src": data_src},
    {"publish_freq": publish_freq},
    {"output_data_type": output_type},
    {"lidar_frame_id": LaunchConfiguration('lidar_frame_id')},
    {"imu_frame_id": LaunchConfiguration('imu_frame_id')},
    {"publish_imu_tf_static": LaunchConfiguration('publish_imu_tf_static')},
    {"publish_imu_pose": LaunchConfiguration('publish_imu_pose')},
    {"imu_extrinsics_config": extrinsics_config_path},
    {"lvx_file_path": lvx_file_path},
    {"user_config_path": user_config_path},
    {"cmdline_input_bd_code": cmdline_bd_code}
]

def generate_launch_description():
    livox_driver = Node(
        package='livox_ros2_driver',
        executable='livox_ros2_driver_node',
        name='livox_lidar_publisher',
        output='screen',
        parameters=livox_ros2_params
        )

    return LaunchDescription([
        DeclareLaunchArgument('lidar_frame_id', default_value=lidar_frame_id),
        DeclareLaunchArgument('imu_frame_id', default_value=imu_frame_id),
        DeclareLaunchArgument('publish_imu_tf_static', default_value='true'),
        DeclareLaunchArgument('publish_imu_pose', default_value='false'),
        livox_driver
    ])
