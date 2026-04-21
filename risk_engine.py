def calculate_risk(row):
    """
    Rule-based risk scoring engine for
    Capital Markets payment transactions.

    Returns:
        score (int): 0-100
        level (str): CRITICAL / HIGH / MEDIUM / LOW
        reasons (str): pipe-separated reasons
    """

    score = 0
    reasons = []

    # Amount-based scoring
    if row["Amount"] > 8000000:
        score += 45
        reasons.append(
            f"Extremely high value: ${row['Amount']:,}"
        )
    elif row["Amount"] > 5000000:
        score += 35
        reasons.append(
            f"High value transaction: ${row['Amount']:,}"
        )
    elif row["Amount"] > 2000000:
        score += 20
        reasons.append(
            f"Medium-high value: ${row['Amount']:,}"
        )

    # Transaction type scoring
    if row["Type"] == "Margin Call":
        score += 20
        reasons.append(
            "Margin Call — elevated settlement risk"
        )
    elif row["Type"] == "Interbank Transfer":
        score += 15
        reasons.append(
            "Interbank transfer — systemic risk flag"
        )

    # Region-based scoring
    high_risk_regions = ["Singapore", "UAE", "Germany"]
    if row["Region"] in high_risk_regions:
        score += 15
        reasons.append(
            f"Region {row['Region']} — enhanced monitoring"
        )

    # Status-based scoring
    if row["Status"] == "Failed":
        score += 25
        reasons.append(
            "Transaction Failed — immediate action needed"
        )
    elif row["Status"] == "Pending":
        score += 10
        reasons.append(
            "Settlement pending — T+1 deadline risk"
        )

    # Priority scoring
    if row["Priority"] == "URGENT":
        score += 10
        reasons.append(
            "Urgent priority flagged by initiator"
        )

    # Currency risk
    if row["Currency"] == "SGD":
        score += 5
        reasons.append(
            "SGD — cross-border currency risk"
        )

    # Cap score at 100
    score = min(score, 100)

    # Determine risk level
    if score >= 80:
        level = "CRITICAL"
    elif score >= 60:
        level = "HIGH"
    elif score >= 40:
        level = "MEDIUM"
    else:
        level = "LOW"

    return score, level, " | ".join(reasons)