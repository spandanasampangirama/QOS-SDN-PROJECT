#!/bin/bash
echo "============================================"
echo "EXPERIMENT 1: Baseline (no congestion)"
echo "============================================"
sudo mn -c 2>/dev/null
echo "Pinging from h1 to server - no load..."
sudo mininet -p 'h1 ping -c 20 10.0.0.10' 2>/dev/null

echo ""
echo "============================================"
echo "EXPERIMENT 2: Congestion WITHOUT QoS"  
echo "============================================"
echo "Starting background flood from h3..."
echo "Check latency in mininet window"

echo ""
echo "============================================"
echo "EXPERIMENT 3: Congestion WITH QoS active"
echo "============================================"
echo "QoS rules already installed - check latency"
