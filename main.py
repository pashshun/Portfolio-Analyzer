from decimal import Decimal

from portfolio.calculations import calculate_shares
from portfolio.loader import load_data
from portfolio.validation import validate_data
from portfolio.visualization import plot_holdings

if __name__ == "__main__":
    filepath: str = input("Enter filename: ")
    try:
        data: list[dict[str, str]] = load_data(filepath)
        if errors := validate_data(data):
            print(errors)
        else:

            holdings: dict[str, Decimal] | str = calculate_shares(data)
            if isinstance(holdings, dict):
                plot_holdings(holdings)
            else:
                print(holdings)

    except FileNotFoundError:
        print("File not found")
