from decimal import Decimal


def calculate_shares(transactions: list[dict[str, str]]) -> str | dict[str, Decimal]:
    holdings_dict: dict[str, Decimal] = {}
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


def calculate_average_cost(transactions: list[dict[str, str]]) -> dict[str, Decimal]:
    shares_dict: dict[str, Decimal] = {}
    costs_dict: dict[str, Decimal] = {}

    for transaction in transactions:
        asset: str = transaction["asset"]
        quantity = Decimal(transaction["quantity"])
        price = Decimal(transaction["price"])

        if asset not in shares_dict:
            shares_dict[asset] = Decimal("0")
            costs_dict[asset] = Decimal("0")

        if transaction["action"] == "BUY":
            shares_dict[asset] += quantity
            costs_dict[asset] += quantity * price

        elif transaction["action"] == "SELL":
            average_cost = costs_dict[asset] / shares_dict[asset]

            shares_dict[asset] -= quantity
            costs_dict[asset] -= average_cost * quantity

            if shares_dict[asset] == 0:
                del shares_dict[asset]
                del costs_dict[asset]

    averages_dict: dict[str, Decimal] = {
        asset: costs_dict[asset] / shares if shares > 0 else Decimal("0")
        for asset, shares in shares_dict.items()
    }
    return averages_dict


def test_calculate_average_cost_rebuy_after_sell_all() -> None:
    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "5",
            "price": "190.00",
            "action": "BUY",
        },
        {
            "asset": "AAPL",
            "date": "2026-01-02",
            "quantity": "5",
            "price": "200.00",
            "action": "SELL",
        },
        {
            "asset": "AAPL",
            "date": "2026-01-03",
            "quantity": "3",
            "price": "210.00",
            "action": "BUY",
        },
    ]

    data: dict[str, Decimal] = calculate_average_cost(content)

    assert data == {"AAPL": Decimal("210")}
