import pytest

from portfolio.loader import load_data


def test_load_data_multiple_rows(tmp_path, monkeypatch) -> None:
    content = """date,asset,action,quantity,price
2026-01-01,AAPL,BUY,5,190.00
2026-01-05,MSFT,BUY,3,420.00
2026-01-10,AAPL,BUY,2,195.00"""

    (tmp_path / "multiple.csv").write_text(content, encoding="UTF-8")
    monkeypatch.setattr("portfolio.loader.DATA_DIR", tmp_path)

    data: list[dict[str, str]] = load_data("multiple.csv")

    assert len(data) == 3
    assert data[0]["asset"] == "AAPL"
    assert data[1]["asset"] == "MSFT"
    assert data[2]["asset"] == "AAPL"


def test_load_data_single_row(tmp_path, monkeypatch) -> None:
    content = """date,asset,action,quantity,price
2026-01-01,AAPL,BUY,5,190.00"""

    (tmp_path / "single.csv").write_text(content, encoding="UTF-8")
    monkeypatch.setattr("portfolio.loader.DATA_DIR", tmp_path)

    data: list[dict[str, str]] = load_data("single.csv")

    assert len(data) == 1
    assert data[0]["asset"] == "AAPL"
    assert data[0]["date"] == "2026-01-01"
    assert data[0]["action"] == "BUY"
    assert data[0]["quantity"] == "5"
    assert data[0]["price"] == "190.00"


def test_load_data_empty(tmp_path, monkeypatch) -> None:
    content = "date,asset,action,quantity,price\n"

    (tmp_path / "empty.csv").write_text(content, encoding="UTF-8")
    monkeypatch.setattr("portfolio.loader.DATA_DIR", tmp_path)

    data: list[dict[str, str]] = load_data("empty.csv")

    assert not data


def test_load_data_missing_file(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr("portfolio.loader.DATA_DIR", tmp_path)

    with pytest.raises(FileNotFoundError):
        load_data("fake.csv")
