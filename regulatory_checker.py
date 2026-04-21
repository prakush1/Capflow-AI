def check_regulatory(row):
    """
    Checks each transaction against regulatory
    frameworks applicable in India and globally:

    - RBI (Reserve Bank of India)
    - SEBI (T+1 Settlement)
    - AML/CFT
    - FATCA
    - FEMA
    - MiFID II
    - ISO 20022
    """

    alerts = []

    # RBI Large Value Threshold
    if (
        row["Amount"] > 1000000
        and row["Currency"] == "INR"
    ):
        alerts.append(
            "🏛 RBI: Large value INR transaction — "
            "regulatory reporting required within T+1"
        )

    # SEBI T+1 Settlement
    if row["Type"] == "Settlement":
        alerts.append(
            "📋 SEBI: T+1 Settlement mandate applies — "
            "funds must clear by 7:30 AM next business day"
        )

    # AML Enhanced Due Diligence
    if row["Region"] in ["UAE", "Singapore"]:
        alerts.append(
            "🌐 AML/CFT: Enhanced Due Diligence required "
            f"for {row['Region']} — high-risk geography flag"
        )

    # FATCA US Dollar Reporting
    if (
        row["Amount"] > 1000000
        and row["Currency"] == "USD"
    ):
        alerts.append(
            "🇺🇸 FATCA: USD transaction above reporting "
            "threshold — US person identification required"
        )

    # FEMA Cross-Border
    if row["Region"] not in ["India"]:
        alerts.append(
            "🌏 FEMA: Cross-border transaction — "
            "foreign exchange management compliance required"
        )

    # MiFID II Reporting
    if row["Type"] in [
        "Settlement",
        "Corporate Action"
    ] and row["Region"] in ["UK", "Germany"]:
        alerts.append(
            "🇪🇺 MiFID II: Transaction reporting required "
            "to European regulatory authority"
        )

    # ISO 20022 Message Type Check
    if row["ISO_Message"] == "pacs.008.001.09":
        alerts.append(
            "📨 ISO 20022: pacs.008 credit transfer message "
            "confirmed — compliant with global standard"
        )

    # Failed Transaction Audit
    if row["Status"] == "Failed":
        alerts.append(
            "⚠ OPERATIONAL: Failed transaction requires "
            "complete audit trail within 24 hours"
        )

    # Margin Call Reporting
    if row["Type"] == "Margin Call":
        alerts.append(
            "📊 SEBI/RBI: Margin call transaction requires "
            "daily position reporting to regulator"
        )

    return (
        alerts
        if alerts
        else ["✅ No regulatory flags identified"]
    )