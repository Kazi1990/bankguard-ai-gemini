<div align="center">

# 🛡️ BANKGUARD AI
### Real-Time Explainable Banking Fraud Detection & Intelligence System

**Google Cloud Native • Gemini 3.1 Flash Lite • BigQuery Analytics • Zero Black-Box**

[![Live Demo](https://img.shields.io/badge/Live_Demo-Cloud_Run-00f2ff?style=for-the-badge&logo=googlecloud)](https://bankguard-ai-850188737831.asia-south1.run.app/)
[![Model](https://img.shields.io/badge/AI-Gemini_3.1_Flash_Lite-8E75B2?style=for-the-badge&logo=googlegemini)](https://ai.google.dev/)
[![Database](https://img.shields.io/badge/Analytics-BigQuery-4285F4?style=for-the-badge&logo=googlebigquery)](https://cloud.google.com/bigquery)
[![Security](https://img.shields.io/badge/Security-Secret_Manager-34A853?style=for-the-badge&logo=googlecloud)](https://cloud.google.com/security/products/secret-manager)
[![License](https://img.shields.io/badge/License-MIT-ff00e0?style=for-the-badge)](LICENSE)

### 🚀 [Live Fraud Monitor](https://bankguard-ai-850188737831.asia-south1.run.app/) &nbsp;|&nbsp; 💻 [GitHub Repository](https://github.com/Kazi1990/bankguard-ai-gemini) &nbsp;|&nbsp; 📖 [Tech Blog](https://kazitravelblog.blogspot.com)

*Architected & Developed by **Kazi Humayun Rashid** (`TechTownByKazi`)*  
*Associated By: **Engr. Faria Sultana***  
*Built for **Google Cloud Gen AI Academy APAC Edition** (Hack2Skill)*

</div>

---

## 🌍 Overview

Traditional banking fraud detection tools rely on opaque, "black-box" numerical risk scores (e.g., *"Risk Score: 87"*), forcing fraud analysts to spend hours manually cross-checking transaction logs, locations, and account baselines before taking action.

**BankGuard AI** eliminates this investigative bottleneck. Built entirely on a serverless **Google Cloud** stack, it combines deterministic anomaly rules with **Gemini 3.1 Flash Lite** to evaluate every incoming transaction against historical account baselines and generate **plain-English, operator-ready explanations** in real time. Analysts monitor a live, color-coded dashboard that auto-refreshes every **3 seconds**, enabling confident intervention in seconds rather than hours.

---

## ✨ Key Features & Value Proposition

| Feature | Description |
| :--- | :--- |
| 🧠 **Explainable AI (Zero Black-Box)** | **Gemini 3.1 Flash Lite** translates raw fraud signals into clear, plain-English analyst reasoning for every flagged transaction. |
| ⚡ **Real-Time Live Monitor** | Single-screen, distraction-free analyst dashboard that auto-refreshes every **3 seconds** without manual page reloads. |
| 🚦 **Color-Coded Triage** | Instant visual hierarchy with **Red (`SUSPICIOUS`)** and **Green (`NORMAL`)** rows for rapid, at-a-glance decision making. |
| 📊 **BigQuery Historical Context** | Logs every transaction and maintains per-account baselines in **Google BigQuery** for enterprise reporting and Looker Studio BI. |
| 🔐 **Zero Hardcoded Credentials** | Server-side API isolation powered by **Google Cloud Secret Manager**—API keys are never exposed in source code or frontend clients. |
| ☁️ **Serverless Auto-Scaling** | Containerized with Docker & Gunicorn on **Google Cloud Run** (`asia-south1`) with built-in HTTPS and zero infrastructure overhead. |
| 🔄 **Resilient Fallback Engine** | Gracefully falls back to deterministic rule explanations if external API keys or cloud services are unconfigured during local testing. |

---

## 🏗️ System Architecture & Data Flow

```text
┌─────────────────────────────┐
│  Incoming Bank Transaction  │  (Account ID, Amount in BDT, Location, Timestamp)
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│   Cloud Run (Flask API)     │  Serverless Python/Gunicorn Backend (asia-south1)
└──────────────┬──────────────┘
               │
       ┌───────┴───────┐
       ▼               ▼
┌─────────────┐ ┌───────────────────────────┐
│  BigQuery   │ │  Rule & Anomaly Engine    │  Evaluates Amount, Location,
│  Baselines  │ │  (Threshold & Velocity)   │  Odd Hours & Rapid Transactions
└──────┬──────┘ └─────────────┬─────────────┘
       └───────────┬──────────┘
                   │  (Credentials fetched securely via Cloud Secret Manager)
                   ▼
┌───────────────────────────────────────────┐
│        Gemini 3.1 Flash Lite API          │  Generates Real-Time Risk Context &
│   (Plain-Language Fraud Explanation)      │  Human-Readable Analyst Reasoning
└──────────────────┬────────────────────────┘
                   │
       ┌───────────┴───────────┐
       ▼                       ▼
┌─────────────┐ ┌───────────────────────────┐
│  BigQuery   │ │   Live Analyst Dashboard  │  Color-Coded Table (Red / Green)
│  Audit Log  │ │   (Auto-Refreshes 3s)     │  Immediate Fraud Triage & Action
└─────────────┘ └───────────────────────────┘
