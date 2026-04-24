# 🚀 QoS-Based SDN Controller using POX & Mininet

---

## 📌 Project Overview

This project demonstrates a **Quality of Service (QoS)-based Software Defined Networking (SDN) controller** using the POX framework.

The aim is to prioritize different types of network traffic and show how SDN can improve performance under congestion.

---

## 🎯 Objectives

* Implement SDN using POX controller
* Create a custom Mininet topology
* Install dynamic **flow rules**
* Simulate traffic congestion
* Demonstrate QoS improvement using latency and throughput

---

## 🧠 Key Concepts

* SDN (Software Defined Networking)
* Control Plane vs Data Plane
* OpenFlow Protocol
* Flow Rules (Match + Action)
* PacketIn events
* QoS (Traffic Prioritization)

---

## 🌐 Network Topology

```
       h1 (High Priority)
         |
       h2
         |
        s1 -------- server
         |
       h3 (Background Traffic)
```

### 📍 Components:

* **h1** → High priority traffic (VoIP)
* **h2** → Normal traffic
* **h3** → Background traffic (creates congestion)
* **server** → Destination node
* **s1** → OpenFlow switch

---

## ⚙️ How It Works

1. Switch connects to POX controller
2. Controller listens for **PacketIn events**
3. Based on traffic type, controller assigns:

   * Priority
   * Flow rules
4. Switch forwards packets accordingly

---

## 🔄 Flow Rule Logic

| Traffic Type | Protocol | Port | Priority |
| ------------ | -------- | ---- | -------- |
| VoIP         | UDP      | 5004 | High     |
| Video        | TCP      | 8080 | Medium   |
| HTTP         | TCP      | 80   | Low      |
| FTP          | TCP      | 21   | Lowest   |

---

## ▶️ How to Run

### Start Controller

```bash
cd ~/qos_project/pox
python3 pox.py log.level --DEBUG ext.qos_controller
```

### Start Topology

```bash
cd ~/qos_project
sudo python3 topology.py
```

### Run Tests

```bash
pingall
h2 iperf -s &
h1 iperf -c h2 -t 5
```

---

## 🧪 Performance Metrics Used

* **Latency** → using `ping`
* **Throughput** → using `iperf`

---

## 📡 Ping Test

![Ping](screenshots/pingall.png)

✔ All hosts are reachable
✔ 0% packet loss confirms correct topology

---

## 🔄 Flow Rules

![Flows](screenshots/flow.png)

✔ Flow rules installed dynamically by controller
✔ Demonstrates match-action mechanism

---

## 📊 Throughput

![Iperf](screenshots/iperf.png)

✔ Measures bandwidth between hosts
✔ Shows network performance

---

## 🚦 QoS Test

![QoS](screenshots/qos.png)

✔ Background traffic creates congestion
✔ Priority traffic is handled efficiently

---

## ⏱️ Latency

![Latency](screenshots/latency.png)

✔ Latency measured using ping
✔ QoS reduces delay under load

---

## 📊 Results & Observation

| Scenario        | Latency        | Observation          |
| --------------- | -------------- | -------------------- |
| Normal          | Low (~0.05ms)  | Smooth communication |
| With Congestion | High (~150ms+) | Delay increases      |
| With QoS        | Low (~0.1ms)   | Performance improved |

👉 QoS significantly improves performance for important traffic.

---

## 🧾 Conclusion

This project demonstrates how SDN enables centralized control of network behavior. By applying QoS policies, critical traffic is prioritized, improving performance even under heavy congestion.

