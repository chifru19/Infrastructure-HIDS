# 🛡️ Infrastructure Command Center (HIDS v4.0)

A multi-threaded Host-based Intrusion Detection System (HIDS) built in Python. This tool provides a unified dashboard for monitoring hardware health and network security anomalies simultaneously.

## 🚀 Overview
Modern infrastructure requires constant visibility. This project bridges the gap between **System Administration** and **Cybersecurity** by correlating hardware performance (CPU/RAM) with live network threats.

### Key Capabilities:
- **📊 Real-time Telemetry:** Uses `psutil` to track CPU and RAM "heartbeats."
- **🚨 Network Sniffing:** Leverages `scapy` to detect unencrypted HTTP (Port 80) traffic.
- **⛔ Behavioral Analysis:** Detects Nmap-style port scanning patterns through source IP tracking.
- **📂 Forensic Logging:** Automatically generates an `infrastructure_audit.log` for post-incident investigation.
- **🧵 Multithreaded Engine:** Uses Python's `threading` to run hardware and network workers concurrently without blocking.

## 🛠️ Installation & Usage
1. **Clone the repo:**
   ```bash
   git clone [https://github.com/yourusername/hids-monitor.git](https://github.com/yourusername/hids-monitor.git)
   Install dependencies: (Bypassing PEP 668 on macOS)

Bash
python3 -m pip install scapy psutil --break-system-packages
Run as SuperUser:

Bash
sudo python3 audit_v4.py
🧠 Lessons Learned
Permission Elevation: Navigating sudo requirements for raw socket access.

Conurrency: Managing thread safety and shared data structures (Port Scan history).

Environment Management: Resolving macOS-specific package installation constraints.


---

## 👤 Part 2: LinkedIn "About" / Resume Section
Use this to summarize your expertise. It uses "Action Verbs" that recruiters love.

> **Infrastructure Security Project | Python HIDS Developer**
> * Developed a high-performance Host Intrusion Detection System (HIDS) utilizing Python to integrate system telemetry with network security protocols.
> * Engineered a multi-threaded architecture to monitor hardware health (CPU/RAM) while simultaneously performing deep-packet inspection (DPI) for unsecure traffic.
> * Implemented behavioral-based detection algorithms to identify and log reconnaissance activities like Port Scanning.
> * Resolved complex deployment issues related to macOS system-managed environments and administrative privilege escalation.

---

### 💡 Pro-Tip for your GitHub
Since you already have the screenshots of the **[SYSTEM] heartbeats** and the **🚨 IDS ALERTS**, you should definitely upload them to your GitHub repository and include them in the README. 

1. Create a folder in your repo called `screenshots`.
2. Add a line in your README like: `![Dashboard View](screenshots/hids_demo.png)`

This visual proof is often the difference between a recruiter clicking "Message" or moving to the next profile. 

**Should we move on to drafting the "Project Description" for your LinkedIn Featured section next, or are you ready to upload the code to GitHub?**