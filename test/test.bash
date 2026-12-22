
#!/bin/bash
# SPDX-FileCopyrightText: 2026 Kazuya Sawazaki
# SPDX-License-Identifier: BSD-3-Clause

dir=~
[ "$1" != "" ] && dir="$1"  
cd $dir/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build
source install/setup.bash
timeout 10 ros2 run ros2_topic_monitor topic_monitor > /tmp/topic_monitor.log
cat /tmp/topic_monitor.log
grep 'Topic: /chatter' /tmp/topic_monitor.log