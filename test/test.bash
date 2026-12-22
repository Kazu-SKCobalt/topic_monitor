
#!/bin/bash
# SPDX-FileCopyrightText: 2026 Kazuya Sawazaki
# SPDX-License-Identifier: BSD-3-Clause

dir=~
[ "$1" != "" ] && dir="$1"  
cd $dir/ros2_ws || exit 1

source /opt/ros/jazzy/setup.bash 
colcon build || exit 1
source install/setup.bash

ros2 run demo_nodes_py talker &
talker_pid=$!

stop_talker() {
    pkill -TERM -P "$talker_pid" 2>/dev/null
    kill "$talker_pid" 2>/dev/null
    wait "$talker_pid" 2>/dev/null
}

trap stop_talker EXIT INT TERM
sleep 3

PYTHONUNBUFFERED=1 timeout 5 ros2 run ros2_topic_monitor topic_monitor \
    > /tmp/topic_monitor.log 2>&1

grep -q 'Topic: /chatter' /tmp/topic_monitor.log || exit 1
cat /tmp/topic_monitor.log