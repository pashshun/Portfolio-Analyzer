from portfolio.validation import validate_data


def test_validate_data_normal() -> None:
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
        },  # noqa: E501
        {
            "asset": "AAPL",
            "date": "2026-02-01",
            "quantity": "3",
            "price": "210.00",
            "action": "SELL",
        },  # noqa: E501
        {
            "asset": "NVDA",
            "date": "2026-02-10",
            "quantity": "4",
            "price": "130.00",
            "action": "BUY",
        },  # noqa: E501
        {
            "asset": "MSFT",
            "date": "2026-03-01",
            "quantity": "2",
            "price": "410.00",
            "action": "BUY",
        },  # noqa: E501
        {
            "asset": "NVDA",
            "date": "2026-03-15",
            "quantity": "1",
            "price": "145.00",
            "action": "SELL",
        },  # noqa: E501
    ]

    data: list[str] = validate_data(content)

    assert not data


def test_validate_data_invalid_action() -> None:
    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "5",
            "price": "190.00",
            "action": "BuY",
        },
        # noqa: E501
        {
            "asset": "MSFT",
            "date": "2026-01-05",
            "quantity": "3",
            "price": "420.00",
            "action": "HOLD",
        },  # noqa: E501
        {
            "asset": "AAPL",
            "date": "2026-01-10",
            "quantity": "2",
            "price": "195.00",
            "action": "BUY",
        },
    ]

    data: list[str] = validate_data(content)

    assert len(data) == 2
    assert data[0] == "Row 1: Action must be BUY or SELL"
    assert data[1] == "Row 2: Action must be BUY or SELL"


def test_validate_data_test_neg_value() -> None:
    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "-5",
            "price": "190.00",
            "action": "BUY",
        },
        # noqa: E501
        {
            "asset": "MSFT",
            "date": "2026-01-05",
            "quantity": "0",
            "price": "-420.00",
            "action": "SELL",
        },  # noqa: E501
        {
            "asset": "AAPL",
            "date": "2026-01-10",
            "quantity": "2",
            "price": "195.00",
            "action": "BUY",
        },
    ]

    data: list[str] = validate_data(content)

    assert len(data) == 3
    assert data[0] == "Row 1: Quantity must be positive and non-zero"
    assert data[1] == "Row 2: Quantity must be positive and non-zero"
    assert data[2] == "Row 2: Price must be positive and non-zero"


def test_validate_data_fractional_quantity() -> None:
    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "5",
            "price": "190.00",
            "action": "BUY",
        },
        # noqa: E501
        {
            "asset": "MSFT",
            "date": "2026-01-05",
            "quantity": "4.58",
            "price": "420.00",
            "action": "SELL",
        },  # noqa: E501
        {
            "asset": "AAPL",
            "date": "2026-01-10",
            "quantity": "2",
            "price": "195.40",
            "action": "BUY",
        },
    ]

    data: list[str] = validate_data(content)

    assert not data


def test_validate_data_invalid_string() -> None:
    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "5",
            "price": "One Hundred",
            "action": "BUY",
        },
        # noqa: E501
        {
            "asset": "MSFT",
            "date": "2026-01-05",
            "quantity": "5",
            "price": "420.00",
            "action": "SELL",
        },  # noqa: E501
        {
            "asset": "AAPL",
            "date": "2026-01-10",
            "quantity": "Two",
            "price": "195",
            "action": "BUY",
        },
    ]

    data: list[str] = validate_data(content)

    assert len(data) == 2
    assert data[0] == "Row 1: Price must be numeric"
    assert data[1] == "Row 3: Quantity must be numeric"


def test_validate_data_invalid_date() -> None:

    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "May 5th, 2026",
            "quantity": "5",
            "price": "100",
            "action": "BUY",
        },
        # noqa: E501
        {
            "asset": "MSFT",
            "date": "2026-01-10",
            "quantity": "5",
            "price": "420.00",
            "action": "SELL",
        },  # noqa: E501
        {
            "asset": "AAPL",
            "date": "2026-32-10",
            "quantity": "2",
            "price": "195",
            "action": "BUY",
        },
    ]

    data: list[str] = validate_data(content)

    assert len(data) == 2
    assert data[0] == "Row 1: Date not valid"
    assert data[1] == "Row 3: Date not valid"


def test_validate_data_missing_data() -> None:
    content: list[dict[str, str]] = [
        {
            "asset": "AAPL",
            "date": "2026-01-01",
            "quantity": "5",
            "action": "BUY",
        },
        # noqa: E501
        {
            "asset": "MSFT",
            "date": "2026-01-05",
            "quantity": "5",
            "price": "420.00",
            "action": "SELL",
        },  # noqa: E501
        {
            "asset": "AAPL",
            "date": "2026-01-10",
            "price": "195",
        },
    ]

    data: list[str] = validate_data(content)

    assert len(data) == 3
    assert data[0] == "Row 1: Price missing"
    assert data[1] == "Row 3: Action missing"
    assert data[2] == "Row 3: Quantity missing"
