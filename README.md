# System Health Monitor

A Python tool that monitors CPU, memory, disk usage and top processes in real time.
Logs alerts to health_log.txt when usage crosses thresholds.

## How to run
pip install psutil
python health_monitor.py

## What I learned
- How psutil reads system metrics from the OS
- File handling with UTF-8 encoding
- Real-time monitoring with threshold-based alerting
- How SRE tools track system health in production

## Deployment
- Deployed and tested on AWS EC2 (Ubuntu 24.04, t2.micro instance)
- Transferred file using SCP and ran remotely via SSH
- Monitored live cloud server metrics in real time