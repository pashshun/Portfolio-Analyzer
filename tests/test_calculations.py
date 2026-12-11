from decimal import Decimal

from portfolio.calculations import calculate_average_cost, calculate_shares


def test_calculate_shares_buy() -> None:
    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "5",
            "price": "190.00",
            "action": "BUY",
        },  # noqa: E501
        {
            "asset": "MSFT",
            "date": "2026-01-05",
            "quantity": "3",
            "price": "420.00",
            "action": "BUY",
        },  # noqa: E501
        {
            "asset": "AAPL",
            "date": "2026-01-10",
            "quantity": "2",
            "price": "195.00",
            "action": "BUY",
        },  # noqa: E501]
    ]

    data: dict[str, Decimal] | str = calculate_shares(content)

    assert isinstance(data, dict)
    assert len(data) == 2
    assert data["AAPL"] == Decimal("7")
    assert data["MSFT"] == Decimal("3")


def test_calculate_shares_sell() -> None:
    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "5",
            "price": "190.00",
            "action": "BUY",
        },  # noqa: E501
        {
            "asset": "AAPL",
            "date": "2026-01-10",
            "quantity": "2",
            "price": "195.00",
            "action": "SELL",
        },  # noqa: E501]
    ]

    data: dict[str, Decimal] | str = calculate_shares(content)

    assert isinstance(data, dict)
    assert len(data) == 1
    assert data["AAPL"] == Decimal("3")


def test_calculate_shares_sell_all() -> None:
    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "5",
            "price": "190.00",
            "action": "BUY",
        },  # noqa: E501
        {
            "asset": "AAPL",
            "date": "2026-01-10",
            "quantity": "5",
            "price": "195.00",
            "action": "SELL",
        },  # noqa: E501]
    ]

    data: dict[str, Decimal] | str = calculate_shares(content)

    assert isinstance(data, dict)
    assert len(data) == 1
    assert data["AAPL"] == Decimal("0")


def test_calculate_shares_sell_multiple() -> None:
    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "5",
            "price": "190.00",
            "action": "BUY",
        },  # noqa: E501
        {
            "asset": "AAPL",
            "date": "2026-01-10",
            "quantity": "3",
            "price": "195.00",
            "action": "SELL",
        },  # noqa: E50
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "7",
            "price": "190.00",
            "action": "BUY",
        },  # noqa: E501
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "2",
            "price": "190.00",
            "action": "BUY",
        },
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "9",
            "price": "190.00",
            "action": "SELL",
        },
        {
            "asset": "DOGE",
            "date": "2026-01-01",
            "quantity": "5",
            "price": "190.00",
            "action": "BUY",
        },  # noqa: E501
        {
            "asset": "DOGE",
            "date": "2026-01-10",
            "quantity": "3",
            "price": "195.00",
            "action": "SELL",
        },  # noqa: E50
        {
            "asset": "DOGE",
            "date": "2026-01-01",
            "quantity": "7",
            "price": "190.00",
            "action": "BUY",
        },  # noqa: E501
        {
            "asset": "DOGE",
            "date": "2026-01-01",
            "quantity": "2",
            "price": "190.00",
            "action": "BUY",
        },
        {
            "asset": "DOGE",
            "date": "2026-01-01",
            "quantity": "1",
            "price": "190.00",
            "action": "SELL",
        },  # noqa: E501
    ]

    data: dict[str, Decimal] | str = calculate_shares(content)

    assert isinstance(data, dict)
    assert len(data) == 2
    assert data["AAPL"] == Decimal("2")
    assert data["DOGE"] == Decimal("10")


def test_calculate_shares_sell_more() -> None:
    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "5",
            "price": "190.00",
            "action": "BUY",
        },  # noqa: E501
        {
            "asset": "AAPL",
            "date": "2026-01-10",
            "quantity": "6",
            "price": "195.00",
            "action": "SELL",
        },  # noqa: E501]
    ]

    data: dict[str, Decimal] | str = calculate_shares(content)

    assert isinstance(data, str)
    assert data == "Row 2: Cannot sell more shares than you own"


def test_calculate_shares_sell_unowned() -> None:
    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "5",
            "price": "190.00",
            "action": "BUY",
        },  # noqa: E501
        {
            "asset": "ALP",
            "date": "2026-01-10",
            "quantity": "2",
            "price": "195.00",
            "action": "SELL",
        },
    ]

    data: dict[str, Decimal] | str = calculate_shares(content)

    assert isinstance(data, str)
    assert data == "Row 2: Cannot sell more shares than you own"


def test_calculate_average_cost_single() -> None:
    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "5",
            "price": "190.00",
            "action": "BUY",
        },  # noqa: E501
    ]

    data: dict[str, Decimal] | str = calculate_average_cost(content)

    assert data == {"AAPL": Decimal(190)}


def test_calculate_average_cost_multiple_buys() -> None:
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
            "price": "210.00",
            "action": "BUY",
        },
    ]

    data: dict[str, Decimal] = calculate_average_cost(content)

    assert data == {"AAPL": Decimal("200")}


def test_calculate_average_cost_multiple_assets() -> None:
    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "5",
            "price": "190.00",
            "action": "BUY",
        },
        {
            "asset": "MSFT",
            "date": "2026-01-02",
            "quantity": "2",
            "price": "400.00",
            "action": "BUY",
        },
    ]

    data: dict[str, Decimal] = calculate_average_cost(content)

    assert data == {
        "AAPL": Decimal("190"),
        "MSFT": Decimal("400"),
    }


def test_calculate_average_cost_after_sell() -> None:
    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "10",
            "price": "190.00",
            "action": "BUY",
        },
        {
            "asset": "AAPL",
            "date": "2026-01-02",
            "quantity": "5",
            "price": "220.00",
            "action": "SELL",
        },
    ]

    data: dict[str, Decimal] = calculate_average_cost(content)

    assert data == {"AAPL": Decimal("190")}


def test_calculate_average_cost_multiple_transactions() -> None:
    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "10",
            "price": "100.00",
            "action": "BUY",
        },
        {
            "asset": "AAPL",
            "date": "2026-01-02",
            "quantity": "5",
            "price": "150.00",
            "action": "BUY",
        },
        {
            "asset": "AAPL",
            "date": "2026-01-03",
            "quantity": "5",
            "price": "120.00",
            "action": "SELL",
        },
    ]

    data = calculate_average_cost(content)

    assert data["AAPL"].quantize(Decimal("0.01")) == Decimal("116.67")


def test_calculate_average_cost_empty() -> None:
    content: list[dict[str, str]] = []

    data: dict[str, Decimal] = calculate_average_cost(content)

    assert not data


def test_calculate_average_cost_sell_all() -> None:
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
    ]

    data: dict[str, Decimal] = calculate_average_cost(content)

    assert not data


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
