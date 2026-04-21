# Product Requirements Document (PRD)

## Project: CapFlow AI Institutional Upgrade
**Status: In Development | Target Release: April 2026**

---

## 1. Product Overview
CapFlow AI is a specialized intelligence layer for Capital Markets payment operations. It acts as an "AI-First Regulatory Command Center" that ingests data from disparate legacy systems (SAP, Murex, Mail, DBs) and provides unified governance.

## 2. Target Audience
- **Tier 1 Investment Banks** (BNY Mellon, JP Morgan, Goldman Sachs)
- **Market Infrastructure Providers** (NSE, BSE, DTCC)
- **Asset Managers & Hedge Funds**

## 3. High-Level Requirements

### R1: Multi-Channel Data Ingestion
- Ingest data from CSV/Excel, SQL Databases, and Email attachments (SharePoint/Teams).
- Support for legacy formats and mapping to ISO 20022 message structures.

### R2: AI Governance & Risk Control (GRC)
- Implement an **AI Kill Switch** to pause processing in case of persistent model drift or anomalous environment triggers.
- Multi-layer fraud detection targeting Capital Markets specific crimes (e.g., wash trading settlements, unusual margin call patterns).

### R3: Transparency & Auditability
- Visual **Data Lineage** mapping (Source to Downstream).
- Detailed forensic log for every AI-detected anomaly.
- Comprehensive Industrial Glossary for SME-level alignment.

### R4: Localization & Regulatory Coverage
- Switchable regulatory frameworks (India/RBI, UAE, US, UK).
- Real-time compliance check for April 2026 mandates (e.g., T+0 exploration, DORA compliance).

## 4. Technical Constraints
- The system must remain "headless" and portable (Streamlit based).
- Must utilize unsupervised learning (Isolation Forest) for core anomaly detection.

---
*Product Manager: Prakush Shende*
