# Functional Requirements Document (FRD)

## CapFlow AI - Capital Markets Payment Intelligence Platform

**Version 1.0 | April 2026**

---

## 1. Transaction Simulation Engine

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-1.1 | System shall generate capital market payment transactions on demand | Must |
| FR-1.2 | Transaction types: Margin Call, Settlement, Custody Transfer, Interbank Transfer, Corporate Action | Must |
| FR-1.3 | Each transaction shall include: ID, SWIFT reference, ISO message type, amount, currency, counterparty, region, status, priority, settlement date | Must |
| FR-1.4 | System shall inject anomalies in ~10% of transactions by default | Should |
| FR-1.5 | User can control volume (10–100 transactions) | Must |

---

## 2. Risk Scoring Engine

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-2.1 | System shall calculate risk score 0–100 for each transaction | Must |
| FR-2.2 | Scoring factors: amount, type, region, status, priority, currency | Must |
| FR-2.3 | Risk levels: CRITICAL (>80), HIGH (60–80), MEDIUM (40–60), LOW (<40) | Must |
| FR-2.4 | Risk reason shall be displayed as human-readable text | Must |
| FR-2.5 | High-risk transactions shall be highlighted in red in all views | Must |

### Scoring Rules

**Amount-based:**
- > $8M: +45 points
- > $5M: +35 points
- > $2M: +20 points

**Type-based:**
- Margin Call: +20 points
- Interbank Transfer: +15 points

**Region-based:**
- Singapore, UAE, Germany: +15 points

**Status-based:**
- Failed: +25 points
- Pending: +10 points

**Priority-based:**
- URGENT: +10 points

**Currency-based:**
- SGD: +5 points

---

## 3. AI Anomaly Detection

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-3.1 | System shall apply Isolation Forest ML model to detect anomalies | Must |
| FR-3.2 | Model shall use Amount and Risk Score as features | Must |
| FR-3.3 | Anomaly confidence score (0–100) shall be calculated | Must |
| FR-3.4 | Each anomaly shall show explainable AI breakdown | Must |
| FR-3.5 | Business impact simulation shall be shown per anomaly | Should |
| FR-3.6 | Normal vs anomaly scatter visualization provided | Must |

### Model Parameters
- Algorithm: Isolation Forest
- Contamination: 10%
- Estimators: 100 trees
- Random State: 42

---

## 4. Dashboard Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-4.1 | Executive Dashboard — KPIs, charts, insights | Must |
| FR-4.2 | Risk Command Center — filtered risk table, critical alerts | Must |
| FR-4.3 | AI Intelligence — anomaly map, XAI, model info | Must |
| FR-4.4 | Operations Monitor — full table, SLA alerts, priority filter | Must |
| FR-4.5 | Compliance — audit trail, risk summary | Must |
| FR-4.6 | Regulatory Alerts — per-regulation alert list | Must |
| FR-4.7 | Product Strategy — vision, personas, roadmap | Should |
| FR-4.8 | Documentation — BRD, FRD, IRD embedded | Should |

---

## 5. Regulatory Alert Engine

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-5.1 | Check each transaction against 8 regulatory rules | Must |
| FR-5.2 | Regulations: RBI, SEBI T+1, AML, FATCA, FEMA, MiFID II, ISO 20022, Margin Call | Must |
| FR-5.3 | Display alert count by regulation type | Must |
| FR-5.4 | Color-code alerts by severity | Should |
| FR-5.5 | Show regulatory reference framework as reference | Should |

---

## 6. Role-Based Access

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-6.1 | Four roles supported: Executive, Risk Officer, Operations Officer, Compliance | Must |
| FR-6.2 | Role selector in sidebar | Must |
| FR-6.3 | All tabs visible to all roles (demo mode) | Must |
| FR-6.4 | Sidebar summary adjusts to live data | Must |

---

## 7. UI/UX Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-7.1 | Dark theme professional UI throughout | Must |
| FR-7.2 | KPI cards with color-coded metrics | Must |
| FR-7.3 | Plotly interactive charts for all visualizations | Must |
| FR-7.4 | Responsive layout (wide mode default) | Must |
| FR-7.5 | Welcome screen when no data generated | Should |
| FR-7.6 | Section headers for clear navigation | Must |
| FR-7.7 | Footer with platform identity | Should |

---

## 8. User Stories

### US-001: Executive Dashboard
**As an** Executive  
**I want** to see total payment value and settlement rate  
**So that** I can assess business health

**Acceptance:** KPI cards visible, update on generate.

---

### US-002: Risk Command Center
**As a** Risk Officer  
**I want** critical transactions highlighted automatically  
**So that** I can act immediately

**Acceptance:** Risk > 80 shows CRITICAL in red, alert detail shown.

---

### US-003: Operations Monitor
**As an** Operations Officer  
**I want** to filter transactions by type, status, region  
**So that** I can focus on my workload

**Acceptance:** 4 filters working, count updates live.

---

### US-004: Compliance Audit Trail
**As a** Compliance Officer  
**I want** a complete audit trail with regulatory flags  
**So that** I can prepare for review

**Acceptance:** All transactions shown, regulatory alerts listed.

---

### US-005: AI Explainability
**As a** Risk Manager  
**I want** AI to explain why a transaction was flagged  
**So that** I can make informed decisions

**Acceptance:** XAI breakdown shown for every anomaly.

---

### US-006: Product Roadmap
**As a** Product Owner  
**I want** a roadmap view inside the app  
**So that** stakeholders can see what is planned

**Acceptance:** 3-phase roadmap with status visible.

---

## 9. Data Schema

### Transaction Fields

| Field | Type | Description |
|-------|------|-------------|
| Txn_ID | String | Unique transaction identifier |
| Type | String | Margin Call, Settlement, etc. |
| Amount | Integer | Transaction amount |
| Currency | String | USD, INR, GBP, EUR, SGD |
| Region | String | US, India, UK, Singapore, Germany, UAE |
| Counterparty | String | Financial institution name |
| Timestamp | Datetime | Transaction timestamp |
| Status | String | Pending, Settled, Failed, Processing |
| Settlement_Date | String | T+1 settlement date |
| SWIFT_Ref | String | SWIFT reference number |
| ISO_Message | String | ISO 20022 message type |
| Initiator | String | Desk A, B, C, D |
| Priority | String | URGENT, NORMAL, LOW |
| Risk_Score | Integer | 0-100 calculated score |
| Risk_Level | String | CRITICAL, HIGH, MEDIUM, LOW |
| Risk_Reason | String | Pipe-separated scoring reasons |
| Anomaly | String | 🔴 Anomaly or 🟢 Normal |
| Anomaly_Score | Float | 0-100 confidence score |

---

## 10. Acceptance Criteria Summary

- [ ] Generate 30 transactions in < 1 second
- [ ] Calculate risk scores 0-100 for all transactions
- [ ] Detect anomalies using Isolation Forest with 10% contamination
- [ ] Display 8 dashboard tabs with appropriate content
- [ ] Generate regulatory alerts for RBI, SEBI, AML, FATCA
- [ ] Show XAI explanations for flagged transactions
- [ ] Render all charts using Plotly
- [ ] Apply dark theme consistently throughout

---

*Document Owner: Business Analyst*
*Last Updated: April 2026*
