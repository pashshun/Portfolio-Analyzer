import datetime
from decimal import Decimal, InvalidOperation


def validate_data(asset_list: list[dict[str, str]]) -> list[str]:
    errors = []
    for num, asset_stats in enumerate(asset_list, start=1):
        try:
            if not asset_stats["asset"]:
                errors.append(f"Row {num}: Asset cannot be empty")
        except (KeyError, TypeError):
            errors.append(f"Row {num}: Asset missing")
        try:
            if asset_stats["action"] not in ("BUY", "SELL"):
                errors.append(f"Row {num}: Action must be BUY or SELL")
        except (KeyError, TypeError):
            errors.append(f"Row {num}: Action missing")
        try:
            if Decimal(asset_stats["quantity"]) <= 0:
                errors.append(f"Row {num}: Quantity must be positive and non-zero")
        except (InvalidOperation, ValueError):
            errors.append(f"Row {num}: Quantity must be numeric")
        except (KeyError, TypeError):
            errors.append(f"Row {num}: Quantity missing")
        try:
            if Decimal(asset_stats["price"]) <= 0:
                errors.append(f"Row {num}: Price must be positive and non-zero")
        except (InvalidOperation, ValueError):
            errors.append(f"Row {num}: Price must be numeric")
        except (KeyError, TypeError):
            errors.append(f"Row {num}: Price missing")
        try:
            datetime.date.fromisoformat(asset_stats["date"])
        except ValueError:
            errors.append(f"Row {num}: Date not valid")
        except (KeyError, TypeError):
            errors.append(f"Row {num}: Date missing")
    return errors
