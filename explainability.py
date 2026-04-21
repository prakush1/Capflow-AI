def explain_anomaly(row):
    """
    Provides human-readable explanation for
    why a transaction was flagged as anomalous.

    Implements basic Explainable AI (XAI) logic
    for Capital Markets payment anomalies.
    """

    explanations = []
    impact = {}

    # Amount explanation
    if row["Amount"] > 5000000:
        explanations.append(
            f"Transaction amount ${row['Amount']:,} is "
            f"significantly above normal threshold of $5M"
        )
        impact["Transaction Amount"] = 60

    # Risk level explanation
    if row["Risk_Level"] in ["CRITICAL", "HIGH"]:
        explanations.append(
            f"Risk level classified as "
            f"{row['Risk_Level']} based on "
            f"multiple scoring factors"
        )
        impact["Risk Classification"] = 25

    # Geography explanation
    if row["Region"] in [
        "Singapore", "UAE", "Germany"
    ]:
        explanations.append(
            f"Transaction originates from "
            f"{row['Region']} — requires "
            f"enhanced due diligence"
        )
        impact["Geographic Risk"] = 15

    # Transaction type explanation
    if row["Type"] == "Margin Call":
        explanations.append(
            "Margin Call transactions carry elevated "
            "settlement and liquidity risk"
        )
        impact["Transaction Type"] = 20

    # Status explanation
    if row["Status"] == "Failed":
        explanations.append(
            "Transaction is in Failed state — "
            "regulatory reporting and audit "
            "trail required"
        )
        impact["Settlement Status"] = 30

    # Default explanation
    if not explanations:
        explanations.append(
            "Statistical deviation detected from "
            "historical transaction patterns "
            "using Isolation Forest model"
        )
        impact["Statistical Pattern"] = 100

    # Normalize impact percentages
    total = sum(impact.values())
    if total > 0:
        impact = {
            k: round((v / total) * 100, 1)
            for k, v in impact.items()
        }

    return explanations, impact


def get_business_impact(row):
    """
    Simulates estimated business impact
    if anomalous transaction is not caught.
    """

    estimated_loss = round(row["Amount"] * 0.15, 0)
    regulatory_penalty = round(row["Amount"] * 0.05, 0)
    delay_hours = 3 if row["Status"] == "Failed" else 1

    return {
        "Estimated Settlement Loss": (
            f"${estimated_loss:,.0f}"
        ),
        "Regulatory Penalty Risk": (
            f"${regulatory_penalty:,.0f}"
        ),
        "Operational Delay": f"{delay_hours} hours",
        "Counterparty Impact": (
            "High"
            if row["Amount"] > 5000000
            else "Medium"
        )
    }