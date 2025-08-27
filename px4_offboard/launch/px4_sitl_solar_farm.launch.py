#!/usr/bin/env python3

import os
from launch import LaunchDescription
from launch.actions import ExecuteProcess, SetEnvironmentVariable
from launch.substitutions import LaunchConfiguration
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    # Get the path to your world file
    package_dir = get_package_share_directory('px4_offboard')
    world_file = os.path.join(package_dir, 'gz_worlds', 'solar_farm_world.sdf')
    
    # PX4 Autopilot directory (adjust if different)
    px4_dir = os.path.expanduser('~/PX4-Autopilot')
    
    return LaunchDescription([
        # Set environment variables
        SetEnvironmentVariable(
            name='PX4_GZ_WORLD',
            value=world_file
        ),
        SetEnvironmentVariable(
            name='GZ_SIM_RESOURCE_PATH',
            value=os.path.join(package_dir, 'gz_worlds')
        ),
        
        # Launch PX4 SITL with your custom world
        ExecuteProcess(
            cmd=['make', 'px4_sitl', 'gz_x500'],
            cwd=px4_dir,
            output='screen',
            shell=True,
            env={
                'PX4_GZ_WORLD': world_file,
                'GZ_SIM_RESOURCE_PATH': os.path.join(package_dir, 'gz_worlds')
            }
        )
    ])