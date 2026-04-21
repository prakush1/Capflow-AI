# Standard Operating Procedure (SOP)

## Title: CapFlow AI Operational Navigator
**Applicability: Operations, Risk, and Compliance Teams**

---

## 1. Project Initialization & Navigation
1. **Startup**: Access the platform via the provided Streamlit URL.
2. **Dashboard Selection**: Use the top tabs to navigate between specific domains:
    - **Management Dashboard**: Focus on enterprise-level KPIs.
    - **Risk & Fraud**: Drill down into specific anomalies.
    - **Compliance**: Review regulatory alerts and audit trails.

## 2. Daily Operations Workflow
### Step 1: Data Ingestion
- Navigate to the **Data Ingest Lab**.
- Upload the latest transaction files (CSV/Excel) or trigger the **Mock DB Fetch**.
- Ensure all records are correctly mapped to ISO 20022 standards.

### Step 2: Risk Review
- Review the **Critical Alerts** panel in the Management Dashboard.
- Investigage anomalies in the **AI Intelligence Hub**.
- Check the **XAI (Explainable AI)** reasoning to understand why a transaction was flagged.

### Step 3: Regulatory Clearing
- Navigate to **GRC & Compliance**.
- Verify that high-value cross-border payments meet RBI/FEMA guidelines.
- Escalate any failed SEBI T+1 settlements to the Settlements Desk.

## 3. Incident Management (AI Kill Switch)
1. **Trigger**: If the AI model exhibits erratic behavior or false-positive rates exceed 30%, the Risk Officer must initiate the **Kill Switch**.
2. **Execution**: Click the `Emergency Kill Switch` in the AI Intelligence Hub.
3. **Forensics**: Review the auto-generated forensic log and escalate to the AI Product Manager (Prakush Shende).

## 4. Maintenance & Support
- **Synthetic Data**: Use the "Regenerate" toggle to refresh testing scenarios.
- **Glossary**: Refer to the **Glossary & SOP** tab for terminology assistance.

---
*Authorized by: Prakush Shende*
