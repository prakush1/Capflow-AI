# Business Requirements Document (BRD)

## CapFlow AI - Capital Markets Payment Intelligence Platform

**Version 1.0 | April 2026 | Status: Approved**

---

## 1. Executive Summary

Capital markets institutions process millions of dollars in high-value payments daily — margin calls, settlements, custody transfers, and interbank flows. The absence of real-time intelligence leads to settlement failures, regulatory breaches, and significant operational losses.

CapFlow AI addresses this gap by providing an AI-powered payment monitoring and risk intelligence platform with India-first regulatory awareness.

---

## 2. Business Problem

### Problem 1: Settlement Failures
- T+1 mandate increases pressure on operations teams
- Manual monitoring cannot scale with volume

### Problem 2: Limited Risk Visibility
- Risk officers lack real-time view of high-risk transactions
- Anomalies detected hours after occurrence

### Problem 3: Regulatory Exposure
- RBI, SEBI, AML requirements growing in complexity
- Manual compliance checking error-prone

### Problem 4: Siloed Information
- Executives, Risk, Ops, Compliance use different systems
- No unified intelligence platform exists

---

## 3. Business Objectives

| ID | Objective |
|----|-----------|
| BO-1 | Reduce settlement failures by 25% |
| BO-2 | Detect payment anomalies in under 5 seconds |
| BO-3 | Provide real-time regulatory compliance alerts |
| BO-4 | Enable role-based intelligence for 4 user types |
| BO-5 | Reduce manual monitoring effort by 60% |
| BO-6 | Prevent estimated $2M+ annual operational loss |

---

## 4. Scope

### IN SCOPE
- Simulated capital market payment transactions
- Real-time risk scoring engine
- AI anomaly detection (Isolation Forest)
- Executive, Risk, Ops, Compliance dashboards
- Regulatory alert engine (RBI, SEBI, AML, FATCA)
- ISO 20022 message type reference
- Explainable AI insights
- Business impact simulation

### OUT OF SCOPE
- Live bank/broker API integration
- Production ML model deployment
- Multi-bank reconciliation engine
- Real-time SWIFT connectivity

---

## 5. Stakeholders

| Role | Responsibility |
|------|----------------|
| Executive / CFO | Strategic oversight, KPI visibility |
| Risk Officer | Real-time anomaly and risk monitoring |
| Operations Officer | Transaction SLA and flow monitoring |
| Compliance Officer | Audit, regulatory, AML monitoring |
| Product Owner | Feature prioritization and roadmap |
| AI PM | Model strategy and explainability |
| BA | Requirements, user stories, acceptance criteria |

---

## 6. Business Benefits

- 25% reduction in settlement failures
- 40% faster anomaly detection vs manual
- 60% reduction in manual monitoring hours
- $2M+ estimated annual loss prevention
- Reduced regulatory penalty exposure
- Improved counterparty confidence
- Audit-ready at all times

---

## 7. Constraints

- Prototype uses simulated data (not live)
- ML model trained on generated dataset
- Regulatory alerts are reference-based (not certified)
- Single deployment environment (Streamlit Cloud)

---

## 8. Assumptions

- Transaction volumes simulated between $100K–$10M
- Regulatory thresholds based on publicly available guidelines
- Risk scoring uses deterministic + probabilistic rules
- Anomaly contamination rate set at 10%

---

## 9. Success Criteria

- Settlement success rate displayed > 90%
- AI model detects anomalies with < 15% false positives
- All 4 roles have distinct, useful intelligence views
- Regulatory alerts correctly mapped to transactions
- Platform loads in under 3 seconds

---

## 10. Risk Categories

| Level | Score Range | Description |
|-------|-------------|-------------|
| CRITICAL | > 80 | Immediate action required |
| HIGH | 60-80 | Enhanced monitoring needed |
| MEDIUM | 40-60 | Standard review |
| LOW | < 40 | Normal operations |

---

## 11. Transaction Types

1. Margin Call
2. Settlement
3. Custody Transfer
4. Interbank Transfer
5. Corporate Action

---

## 12. Supported Regions

US, India, UK, Singapore, Germany, UAE

---

## 13. Regulatory Frameworks

- RBI (Reserve Bank of India)
- SEBI T+1 Settlement Mandate
- AML/CFT Compliance
- FATCA Reporting
- FEMA Cross-Border
- MiFID II
- ISO 20022

---

*Document Owner: Product Owner*
*Last Updated: April 2026*
