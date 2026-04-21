import random
import datetime
import pandas as pd


def generate_transactions(n=20):
    """
    Simulates Capital Markets payment transactions
    including Margin Calls, Settlements,
    Custody Transfers, Interbank Transfers
    and Corporate Actions.
    """

    types = [
        "Margin Call",
        "Settlement",
        "Custody Transfer",
        "Interbank Transfer",
        "Corporate Action"
    ]

    regions = [
        "US",
        "India",
        "UK",
        "Singapore",
        "Germany",
        "UAE"
    ]

    counterparties = [
        "Goldman Sachs",
        "JP Morgan",
        "Morgan Stanley",
        "HDFC Bank",
        "SBI Capital",
        "Barclays",
        "Deutsche Bank",
        "NSE Clearing",
        "CCIL",
        "BSE Limited",
        "Citibank India",
        "ICICI Securities"
    ]

    currencies = ["USD", "INR", "GBP", "EUR", "SGD"]

    statuses = [
        "Pending",
        "Settled",
        "Failed",
        "Processing"
    ]

    transactions = []

    for i in range(n):
        amount = random.randint(100000, 10000000)
        txn_type = random.choice(types)
        region = random.choice(regions)
        counterparty = random.choice(counterparties)
        currency = random.choice(currencies)
        status = random.choice(statuses)

        # Inject anomalies in ~10% of transactions
        if random.random() < 0.1:
            amount = random.randint(8000000, 15000000)

        txn = {
            "Txn_ID": f"TXN{datetime.datetime.now().strftime('%M%S')}{random.randint(10, 99)}",
            "Type": txn_type,
            "Amount": amount,
            "Currency": currency,
            "Region": region,
            "Counterparty": counterparty,
            "Timestamp": (
                datetime.datetime.now()
                - datetime.timedelta(
                    minutes=random.randint(0, 120)
                )
            ),
            "Status": status,
            "Settlement_Date": (
                datetime.date.today()
                + datetime.timedelta(days=1)
            ).strftime("%Y-%m-%d"),
            "SWIFT_Ref": (
                f"SWFT-{region[:2].upper()}-{random.randint(1000, 9999)}-{random.randint(1000, 9999)}"
            ),
            "ISO_Message": random.choice(["pacs.008.001.09", "pacs.009.001.08", "camt.053.001.08"]),
            "Initiator": random.choice([
                "Murex Desk",
                "Geneva Portfolio",
                "Bloomberg TSOX",
                "Manual Entry"
            ]),
            "Priority": random.choice([
                "URGENT",
                "NORMAL",
                "LOW"
            ])
        }

        transactions.append(txn)

    return pd.DataFrame(transactions)