# Self-Healing Infrastructure using Prometheus, Alertmanager and Ansible

## Project Overview
This project automatically detects NGINX service failures and recovers the service using monitoring and automation tools.

## Architecture
The project uses two AWS EC2 Ubuntu instances.

### Server 1 – Monitoring and Automation
- Prometheus
- Alertmanager
- Flask Webhook
- Ansible

### Server 2 – Application Server
- NGINX Web Server
- Prometheus Node Exporter
- Custom NGINX Health Check Script

## Workflow
1. Prometheus collects server metrics.
2. Node Exporter exposes NGINX health status.
3. Prometheus detects when NGINX is down.
4. Alertmanager forwards the alert to Flask.
5. Flask triggers an Ansible playbook.
6. Ansible restarts NGINX on the application server.
7. Prometheus verifies service recovery.

## Technologies Used
- AWS EC2
- Ubuntu Linux
- Prometheus
- Alertmanager
- Node Exporter
- Python Flask
- Ansible
- NGINX
- Bash scripting

## Project Result
Successfully tested automatic NGINX recovery after stopping the service.

## Repository Structure
```text
self-healing-infrastructure/
├── inventory.ini
├── webhook.py
├── nginx-recovery.yml
└── README.md
```

## Security Notes
- Do not upload AWS private keys or credentials.
- Replace private IP addresses with your own environment settings when deploying.
- Restrict access to monitoring and webhook services.

