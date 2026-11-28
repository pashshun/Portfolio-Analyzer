import csv
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"


def load_data(filename: str) -> list[dict[str, str]]:
    """
    Load in a CSV file and convert data to a list

    Args:
        filename (str): File to be imported

    Returns:
        list[dict[str, str]]: List of dictionaries containing asset, date, quantity, price, and action
    """  # noqa: E501

    file_path = DATA_DIR / filename

    with open(file_path, "r", newline="", encoding="UTF-8") as f:
        reader = csv.DictReader(f)

        dict_list: list[dict[str, str]] = [
            {
                "asset": row["asset"],
                "date": row["date"],
                "quantity": row["quantity"],
                "price": row["price"],
                "action": row["action"],
            }
            for row in reader
        ]

        return dict_list
