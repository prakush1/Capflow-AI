# Implementation Requirements Document (IRD)

## CapFlow AI - Capital Markets Payment Intelligence Platform

**Version 1.0 | April 2026**

---

## 1. Technical Architecture

### Layer 1 — UI (Presentation)
- **Framework:** Streamlit 1.32
- **Charts:** Plotly Express + Graph Objects
- **Styling:** Custom CSS (dark enterprise theme)
- **Layout:** Wide mode, multi-tab navigation

### Layer 2 — Business Logic
- **Risk Engine:** `risk_engine.py`
- **Regulatory Checker:** `regulatory_checker.py`
- **Transaction Generator:** `transaction_generator.py`

### Layer 3 — AI/ML
- **Model:** Isolation Forest (scikit-learn)
- **Explainability:** `explainability.py` (custom XAI)
- **Features:** Amount, Risk Score
- **Anomaly Detector:** `anomaly_detector.py`

### Layer 4 — Data
- **Storage:** Streamlit Session State
- **Format:** Pandas DataFrame
- **Persistence:** None (prototype scope)

---

## 2. Technology Stack

| Component | Technology | Version |
|-----------|------------|---------|
| Language | Python | 3.11 |
| Framework | Streamlit | 1.32.0 |
| Data | Pandas | 2.2.0 |
| Numerical | NumPy | 1.26.4 |
| ML | Scikit-learn | 1.4.0 |
| Visualization | Plotly | 5.19.0 |
| Deployment | Streamlit Cloud | - |
| Version Control | GitHub | - |

---

## 3. Module Architecture

```
app.py                      # Main application entry point
├── transaction_generator.py # Payment simulation
├── risk_engine.py           # Risk scoring logic
├── anomaly_detector.py      # Isolation Forest ML
├── explainability.py        # XAI and business impact
├── regulatory_checker.py    # Regulatory rule engine
└── requirements.txt         # Dependency management
```

### Module Responsibilities

**app.py**
- Streamlit page configuration
- Session state management
- Sidebar controls
- Tab navigation
- Data visualization
- HTML/CSS styling

**transaction_generator.py**
- Random transaction generation
- Anomaly injection (~10%)
- SWIFT/ISO reference generation
- Counterparty selection

**risk_engine.py**
- Rule-based scoring algorithm
- Score calculation (0-100)
- Risk level classification
- Reason generation

**anomaly_detector.py**
- Isolation Forest model initialization
- Anomaly prediction
- Score normalization
- Confidence calculation

**explainability.py**
- Anomaly explanation generation
- Impact attribution
- Business impact simulation

**regulatory_checker.py**
- RBI rule checking
- SEBI T+1 validation
- AML/CFT flagging
- FATCA threshold checking
- FEMA compliance
- MiFID II reporting

---

## 4. Data Flow

```
Step 1: User clicks Generate
        ↓
        transaction_generator.py
        ↓
Step 2: Transactions stored in session state
        ↓
Step 3: risk_engine.py calculates score per transaction
        ↓
Step 4: anomaly_detector.py runs Isolation Forest
        ↓
Step 5: Results passed to all dashboard tabs
        ↓
Step 6: regulatory_checker.py generates alerts
        ↓
Step 7: explainability.py provides XAI per anomaly
        ↓
Step 8: All components rendered via Streamlit UI
```

---

## 5. Performance Requirements

| Operation | Target |
|-----------|--------|
| Transaction generation | < 1 second for 100 records |
| Risk scoring | < 0.5 seconds for 100 records |
| ML model inference | < 2 seconds |
| Dashboard render | < 3 seconds |
| Chart load | < 1 second per chart |

---

## 6. Security Considerations

- No real banking credentials or PII used
- All data is simulated and ephemeral
- Session state cleared on browser close
- No external API calls (fully self-contained)
- Role-based access is demonstrative (not enforced)

---

## 7. Deployment Guide

### Local Deployment

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Streamlit Cloud Deployment

1. Push all files to GitHub repository
2. Visit [share.streamlit.io](https://share.streamlit.io)
3. Connect GitHub repo
4. Set main file: `app.py`
5. Click Deploy — live in ~2 minutes

### Render Deployment

1. Create new Web Service
2. Connect GitHub repo
3. Build command: `pip install -r requirements.txt`
4. Start command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
5. Deploy

### Docker Deployment (Future)

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501"]
```

---

## 8. Testing Strategy

### Unit Tests
- `transaction_generator` output schema validation
- `risk_engine` score range verification (0-100)
- `anomaly_detector` output labels check
- `regulatory_checker` alert generation
- `explainability` impact calculation

### Integration Tests
- End-to-end: generate → score → detect → display
- Multi-tab navigation
- Filter functionality
- Chart rendering

### User Acceptance Testing
- Each role view checked for accuracy
- Regulatory alerts match transactions
- XAI explanations display correctly

### Performance Testing
- 100 transactions processed in < 3 seconds total
- Dashboard loads in < 3 seconds
- All charts render in < 1 second each

---

## 9. Future Enhancements

### Phase 2: AI Layer (Q2 2026)
- PostgreSQL persistent storage
- Advanced ML features (time-based patterns)
- Settlement delay prediction model
- Counterparty risk score engine
- Advanced filtering & search

### Phase 3: Enterprise (Q3 2026)
- Apache Kafka streaming simulation
- FastAPI backend for API layer
- React.js frontend upgrade
- PDF auto-report generation
- Docker containerization
- AWS/Azure cloud deployment

---

## 10. Domain Reference

### Payment Types Covered
| Type | Description |
|------|-------------|
| Margin Call | Triggered by market position change |
| Settlement | T+1 equity/derivative settlement |
| Custody Transfer | Between custodian accounts |
| Interbank Transfer | SWIFT/ISO 20022 based |
| Corporate Action | Dividend, buyback payments |

### ISO 20022 Messages
| Message | Description |
|---------|-------------|
| pacs.008 | FI to FI Customer Credit Transfer |
| pacs.002 | Payment Status Report |
| camt.052 | Bank Account Report |
| camt.053 | Bank Account Statement |

### SWIFT Message Types (Legacy)
| Message | Description |
|---------|-------------|
| MT103 | Single Customer Credit Transfer |
| MT202 | General Financial Institution Transfer |
| MT950 | Statement Message |

---

## 11. File Structure

```
CapFlow-AI/
├── app.py                      # Main application (~2000 lines)
├── transaction_generator.py    # ~80 lines
├── risk_engine.py              # ~90 lines
├── anomaly_detector.py         # ~40 lines
├── explainability.py           # ~80 lines
├── regulatory_checker.py       # ~90 lines
├── requirements.txt            # 5 dependencies
├── README.md                   # Project documentation
└── docs/
    ├── BRD.md                  # Business Requirements
    ├── FRD.md                  # Functional Requirements
    └── IRD.md                  # Implementation Requirements
```

---

## 12. Configuration

### Session State Variables
```python
st.session_state.transactions    # DataFrame
st.session_state.generated        # Boolean
st.session_state.total_generated  # Integer
st.session_state.last_updated     # String (HH:MM:SS)
```

### Sidebar Controls
- Role selector (4 options)
- Transaction volume slider (10-100)
- Generate button
- Clear button

---

## 13. Color Palette

| Purpose | Color | Hex |
|---------|-------|-----|
| Primary Blue | Background | #060d1a |
| Accent Blue | Headers | #60a5fa |
| Critical | Risk High | #ef4444 |
| High | Risk Medium | #f59e0b |
| Success | Settled | #10b981 |
| Info | Processing | #3b82f6 |
| Purple | Anomaly | #8b5cf6 |

---

## 14. Chart Configuration

All Plotly charts use:
- Transparent background
- Dark paper background
- Light gray font
- Blue title font
- Interactive hover tooltips
- Consistent color schemes

---

*Document Owner: Implementation Team*
*Last Updated: April 2026*
