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
