from setuptools import find_packages, setup

package_name = 'ros2_topic_monitor'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='chika',
    maintainer_email='chikazu0719@icloud.com',
    description='monitors topic publishers and subscribers',
    license='BSD-3-Clause',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'topic_monitor = topic_monitor.topic_monitor:main',
        ],
    },
)
