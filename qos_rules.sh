#!/bin/bash
echo "=== Installing QoS Priority Rules ==="

sudo ovs-vsctl set port s1-eth4 qos=@newqos \
  -- --id=@newqos create qos type=linux-htb \
     queues:0=@q0 queues:1=@q1 queues:2=@q2 queues:3=@q3 \
  -- --id=@q0 create queue other-config:min-rate=4000000  other-config:max-rate=10000000 \
  -- --id=@q1 create queue other-config:min-rate=3000000  other-config:max-rate=10000000 \
  -- --id=@q2 create queue other-config:min-rate=2000000  other-config:max-rate=10000000 \
  -- --id=@q3 create queue other-config:min-rate=1000000  other-config:max-rate=10000000

echo "Queues created!"

sudo ovs-ofctl add-flow s1 "priority=100,udp,tp_dst=5004,actions=set_queue:0,normal"
sudo ovs-ofctl add-flow s1 "priority=80,tcp,tp_dst=8080,actions=set_queue:1,normal"
sudo ovs-ofctl add-flow s1 "priority=50,tcp,tp_dst=80,actions=set_queue:2,normal"
sudo ovs-ofctl add-flow s1 "priority=10,tcp,tp_dst=21,actions=set_queue:3,normal"

echo "=== Flow rules installed! ==="
sudo ovs-ofctl dump-flows s1
