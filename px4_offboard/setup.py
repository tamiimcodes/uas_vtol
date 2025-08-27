import os
from glob import glob
from setuptools import setup

package_name = 'px4_offboard'

def get_data_files(directory):
    """Recursively get all files in a directory for data_files"""
    data_files = []
    for root, dirs, files in os.walk(directory):
        if files:
            # Create the target directory path
            target_dir = os.path.join('share', package_name, root)
            # Get all files in this directory
            file_paths = [os.path.join(root, file) for file in files]
            data_files.append((target_dir, file_paths))
    return data_files

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/ament_index/resource_index/packages',
            ['resource/' + 'visualize.rviz']),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name), glob('launch/*launch.[pxy][yma]*')),
        (os.path.join('share', package_name), glob('resource/*rviz')),
        # (os.path.join('share', package_name), ['scripts/TerminatorScript.sh'])
    ] + get_data_files('gz_worlds'),  # This handles all nested directories
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Braden',
    maintainer_email='braden@arkelectron.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
                'offboard_control = px4_offboard.offboard_control:main',
                'visualizer = px4_offboard.visualizer:main',
                'velocity_control = px4_offboard.velocity_control:main',
                'control = px4_offboard.control:main',
                'processes = px4_offboard.processes:main'
        ],
    },
)
