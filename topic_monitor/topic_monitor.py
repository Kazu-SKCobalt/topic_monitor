
#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Kazuya Sawazaki
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
import subprocess
from std_msgs.msg import String

class TopicMonitor(Node):
    def __init__(self):
        super().__init__('topic_monitor')
        self.prev_conns = None
        self.timer = self.create_timer(1.0, self.monitor_topics)
        self.publisher = self.create_publisher(String, '/topic_monitor/status',10)

    def get_node_name(self, info):
        namespace = info.node_namespace.rstrip('/')

        if namespace:
            return f'{namespace}/{info.node_name}'
        return f'/{info.node_name}'

    def monitor_topics(self):
        subprocess.run(['clear'], check=False)

        topics = self.get_topic_names_and_types()
        curr_conns = {}

        for topic_name, topic_types in sorted(topics):
            if topic_name == '/topic_monitor/status':
                continue

            pub = self.get_publishers_info_by_topic(
                topic_name
            )

            sub = self.get_subscriptions_info_by_topic(
                topic_name
            )

            pub_nodes = sorted({
                self.get_node_name(info)
                for info in pub
            })

            sub_nodes = sorted({
                self.get_node_name(info)
                for info in sub
            })

            pub_count = len(pub)
            sub_count = len(sub)

            curr_conns[topic_name] = (
                pub_count,
                sub_count
            )

            print(f'Topic: {topic_name}')
            print(f'Type: {", ".join(topic_types)}')

            print(f'Publisher: {pub_count}')
            for name in pub_nodes:
                print(f'  - {name}')

            print(f'Subscriber: {sub_count}')
            for name in sub_nodes:
                print(f'  - {name}')

            if self.prev_conns is not None:
                prev = self.prev_conns.get(topic_name)
                if prev is None:
                    print('  [新しいトピックを検出]')
                elif prev != curr_conns[topic_name]:
                    print('  [接続数が変化しました]')

            print('-' * 45)

        if self.prev_conns is not None:
            rm_topics = ( 
                set(self.prev_conns)
                - set(curr_conns)
            )

            for topic in sorted(rm_topics):
                print(f'[トピックが消えました] {topic}')

            print('-' * 45)
        msg = String()
        msg.data = str(curr_conns)
        self.publisher.publish(msg)

        self.prev_conns = curr_conns

        print()


def main():
    rclpy.init()
    node = TopicMonitor()
    
    rclpy.spin(node)


if __name__ == '__main__':
    main()
