from decimal import Decimal


def calculate_shares(transactions: list[dict[str, str]]) -> str | dict[str, Decimal]:
    holdings_dict = {}
    for num, transaction in enumerate(transactions, start=1):
        if transaction["action"] == "BUY":
            if transaction["asset"] in holdings_dict:
                holdings_dict[transaction["asset"]] += Decimal(transaction["quantity"])
            else:
                holdings_dict[transaction["asset"]] = Decimal(transaction["quantity"])
        elif (
            holdings_dict.get(transaction["asset"], 0)
            - Decimal(transaction["quantity"])
            < 0
        ):
            return f"Row {num}: Cannot sell more shares than you own"
        else:
            holdings_dict[transaction["asset"]] -= Decimal(transaction["quantity"])
    return holdings_dict
