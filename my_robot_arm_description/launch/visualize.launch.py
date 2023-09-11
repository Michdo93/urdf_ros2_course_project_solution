import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import ExecuteProcess, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_prefix

import xacro


def generate_launch_description():

    pkg_my_robot_arm_description = get_package_share_directory('my_robot_arm_description')

    xacro_file = os.path.join(pkg_my_robot_arm_description, 'urdf', 'my_robot_arm.xacro')

    # convert XACRO file into URDF
    doc = xacro.parse(open(xacro_file))
    xacro.process_doc(doc)
    params = {'robot_description': doc.toxml()}

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[params],
        emulate_tty=True,
    )

    ### RVIZ

    # RVIZ Configuration
    rviz_config_dir = os.path.join(pkg_my_robot_arm_description, 'rviz', 'my_robot_arm.rviz')


    rviz_node = Node(
            package='rviz2',
            executable='rviz2',
            output='screen',
            name='rviz_node',
            parameters=[{'use_sim_time': True}],
            arguments=['-d', rviz_config_dir])

    ### RQT JOINT PUBLISH

    joint_state_publisher_gui_node = Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            output='screen',
            name='joint_state_publisher_gui_node')


    return LaunchDescription([
        robot_state_publisher,
        rviz_node,
        joint_state_publisher_gui_node
    ])
