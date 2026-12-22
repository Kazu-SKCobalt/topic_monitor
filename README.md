# topic_monitor

## topic_monito

![test](https://github.com/Kazu-SKCobalt/topic_monitor/actions/workflows/test.yml/badge.svg)

ROS 2で使用されているトピックのトピック名、メッセージ型、パブリッシャーとサブスクライバの数、接続しているノード名を端末に表示するものです。

またその結果は /topic_monitor/status　に配信します。

## ノード

- /topic_monitor

 ROS 2のトピック情報を1秒ごとに取得し、端末に表示するノードです。1秒前に取得したものと比較し、以下の変化を検出することができます。

 - 新しいトピックの検出
 - パブリッシャー及びサブスクライバの数の変化
 - トピックの削除

## トピック
 
 Publish

- トピック名 /topic_monitor/status
- メッセージ型　std_msgs/msg/String
- 内容　対象のトピック名、Publisher数、Subscriber数

結果を1秒ごとに配信します。
　
## 使用方法

　ROS 2 Jazzyの環境で、ワークスペースをビルドして実行します。

　```bash
$ cd ~/ros2_ws
$ colcon build 
$ source ~/.bashrc
$ ros2 run ros2_topic_monitor topic_monitor
  ```

起動すると各トピックの情報が表示されます。

別の端末で以下のコマンドを実行すると、結果を確認できます。

```bash
$ ros2 topic echo /topic_monitor/status
```

## 動作環境
- Ubuntu 24.04 LTS
- ROS 2:Jazzy

## テスト環境

- Ubuntu 24.04 LTS

## ライセンス

- このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。
- © 2026 Kazuya Sawazaki
- テストでは、ROS 2のサンプルパッケージ demo_nodes_py を使用しています。