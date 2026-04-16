# 🛡️ Python Network Intrusion Detection System (NIDS)

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Security](https://img.shields.io/badge/Type-Network%20Security-red)
![Status](https://img.shields.io/badge/Status-Active-success)

---

## 📌 Overview

This project is a **real-time Network Intrusion Detection System (NIDS)** built using Python and Scapy. It captures live network traffic and analyzes packets to detect suspicious activities such as:

- 🚨 ICMP (Ping) attacks  
- 🚨 HTTP traffic monitoring  
- 🚨 SYN flood / Port scanning  

---

## 🎯 Features

- 📡 Real-time packet sniffing  
- 🔍 Protocol inspection (IP, TCP, ICMP)  
- 🚨 Alert system for suspicious activities  
- ⏱️ Time-based SYN packet tracking  
- ⚡ Lightweight and easy to run  

---

## 🏗️ Project Structure

```
CodeAlpha_Network-IDS/
│── IDS.py
│── README.md
```

---

## ⚙️ Tech Stack

- **Language:** Python 3.x  
- **Library:** Scapy  
- **Platform:** Windows / VS Code  

---

## 🚀 Installation & Setup

### 1. Clone the Repository

```
git clone https://github.com/Namankumar24/CodeAlpha_Network-IDS.git
cd CodeAlpha_Network-IDS
```

### 2. Install Dependencies

```
pip install scapy
```

### 3. Run the IDS

```
python IDS.py
```

> ⚠️ Run terminal as **Administrator** for packet capturing.

---

## 🧠 How It Works

The IDS captures packets using Scapy and applies detection rules:

### 🔹 ICMP Detection (Ping)

```
⚠️ [ICMP ALERT] Ping detected: 192.168.x.x -> 142.x.x.x
```

### 🔹 HTTP Traffic Monitoring

```
⚠️ [HTTP ALERT] 192.168.x.x accessed web server
```

### 🔹 Port Scan Detection (SYN Flood)

- Time Window: **10 seconds**
- Threshold: **10 packets**

```
🚨 [PORT SCAN ALERT] Suspicious activity detected
```

---

## 📊 Sample Output

```
🚀 IDS Running... Press Ctrl+C to stop

⚠️ [ICMP ALERT] Ping detected: 10.x.x.x -> 142.x.x.x
⚠️ [HTTP ALERT] 10.x.x.x accessed web server
🚨 [PORT SCAN ALERT] Suspicious activity from 192.168.x.x
```

---

## ⚠️ Limitations

- Basic rule-based detection  
- No automatic blocking (IDS only)  
- Limited protocol support  

---

## 🚀 Future Improvements

- 📈 Dashboard visualization  
- 📁 Logging system  
- 🧠 ML-based detection  
- 🔐 Auto-block malicious IPs  

---

## 🎓 Learning Outcomes

- Packet analysis using Scapy  
- Intrusion detection concepts  
- Real-time traffic monitoring  

---

## ⚠️ Disclaimer

This project is for **educational purposes only**.  
Do not use it without proper authorization.

---

## 👨‍💻 Author

**Naman Kumar**

---

## ⭐ Support

If you found this useful:

- ⭐ Star the repo  
- 🍴 Fork it  
- 📢 Share it  
