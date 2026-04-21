from sklearn.ensemble import IsolationForest
import pandas as pd
import numpy as np


def detect_anomalies(df):
    """
    Applies Isolation Forest ML model to detect
    anomalous payment patterns.

    Model: IsolationForest
    Features: Amount, Risk_Score
    Contamination: 10%
    """

    if len(df) < 10:
        df["Anomaly"] = "Insufficient Data"
        df["Anomaly_Score"] = 0.0
        df["Anomaly_Confidence"] = 0.0
        return df

    features = df[["Amount", "Risk_Score"]].copy()

    model = IsolationForest(
        contamination=0.1,
        random_state=42,
        n_estimators=100
    )

    df["Anomaly_Raw"] = model.fit_predict(features)

    raw_scores = model.decision_function(features)

    # Normalize to 0-100
    min_score = raw_scores.min()
    max_score = raw_scores.max()

    if max_score != min_score:
        normalized = (
            (raw_scores - min_score)
            / (max_score - min_score)
            * 100
        )
    else:
        normalized = np.zeros(len(raw_scores))

    df["Anomaly_Score"] = normalized.round(2)

    df["Anomaly_Confidence"] = (
        100 - df["Anomaly_Score"]
    ).round(2)

    df["Anomaly"] = df["Anomaly_Raw"].apply(
        lambda x: "🔴 Anomaly" if x == -1 else "🟢 Normal"
    )

    return df