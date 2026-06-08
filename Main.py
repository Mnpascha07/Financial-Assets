import json
from datetime import datetime
from portfolio import Portfolio
from database import create_tables, add_transaction_to_db, load_transactions_from_db, add_existing_transaction_to_db

FILE_NAME = "transactions.json"


class Transaction:
    def __init__(self, kind, symbol, shares, price, timestamp=None):
        self.kind = kind
        self.symbol = symbol
        self.shares = float(shares)
        self.price = float(price)

        # If timestamp not provided, set it to current time
        if timestamp is None:
            self.timestamp = datetime.now().isoformat(timespec="seconds")
        else:
            self.timestamp = timestamp

    def total_value(self):
        return self.shares * self.price

    def to_dict(self):
        """Convert Transaction object -> plain dict (JSON-safe)."""
        return {
            "kind": self.kind,
            "symbol": self.symbol,
            "shares": self.shares,
            "price": self.price,
            "timestamp": self.timestamp
        }

    @classmethod
    def from_dict(cls, data):
        """Convert plain dict -> Transaction object."""
        return cls(
            data["kind"],
            data["symbol"],
            data["shares"],
            data["price"],
            data.get("timestamp")  # safe if older files have no timestamp
        )


def load_transactions():
    """Load from JSON file -> return list[Transaction]."""
    try:
        with open(FILE_NAME, "r") as f:
            data = json.load(f)  # list of dicts
            return [Transaction.from_dict(item) for item in data]
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        # If the file exists but is empty/corrupted, start fresh
        return []


def save_transactions(transactions):
    """Save list[Transaction] -> JSON file."""
    with open(FILE_NAME, "w") as f:
        data = [t.to_dict() for t in transactions]
        json.dump(data, f, indent=2)


def prompt_float(message):
    """Keep asking until user enters a valid float."""
    while True:
        raw = input(message).strip()
        try:
            return float(raw)
        except ValueError:
            print("Please enter a valid number.")


def prompt_kind():
    """Keep asking until user enters buy or sell."""
    while True:
        kind = input("Type (buy or sell): ").strip().lower()
        if kind in ("buy", "sell"):
            return kind
        print("Please type 'buy' or 'sell'.")


def add_transaction(transactions):
    kind = prompt_kind()
    symbol = input("Symbol (like AAPL): ").strip().upper()
    shares = prompt_float("Shares: ")
    price = prompt_float("Price per share: ")

    add_transaction_to_db(kind, symbol, shares, price)

    transactions.clear()
    transactions.extend(load_transactions_from_db(Transaction))

    print("Saved to database.")

def check_holdings(transactions):
    p = Portfolio(transactions)
    h = p.holdings()
    print("\nHoldings:")
    for symbol, shares in h.items():
        print(symbol, shares)

def view_transactions(transactions):
    p = Portfolio(transactions)
    if len(transactions) == 0:
        print("No transactions yet.")
        return

    print(f"\nPortfolio loaded with {len(p.transactions)} transactions:")
    for i, t in enumerate(transactions):
        print(
            f"{i}: {t.timestamp} | {t.kind.upper():4} | {t.symbol:5} | "
            f"{t.shares} @ {t.price} | total = {t.total_value():.2f}"
        )

    # Simple useful calculation: total spent on buys
    total_buys = 0.0
    for t in transactions:
        if t.kind.lower() == "buy":
            total_buys += t.total_value()

    print(f"\nTotal spent on buys: {total_buys:.2f}")

def migrate_json_to_db():
    old_transactions = load_transactions()

    for t in old_transactions:
        add_existing_transaction_to_db(
            t.kind,
            t.symbol,
            t.shares,
            t.price,
            t.timestamp
        )

    print(f"Migrated {len(old_transactions)} transactions from JSON to database.")

def main():
    create_tables()
    transactions = load_transactions_from_db(Transaction)

    while True:
        print("\n--- Finance Tracker ---")
        print("1 Add transaction")
        print("2 View transactions")
        print("3 View Holdings")
        print("4 View Positions")
        print("5 Quit")
        print("6 Migrate json transactions")

        choice = input("Choose: ").strip()

        if choice == "1":
            add_transaction(transactions)
        elif choice == "2":
            view_transactions(transactions)
        elif choice == "3":
            check_holdings(transactions)
        elif choice == "4":
            p = Portfolio(transactions)
            positions = p.positions()

            print("\nPositions:")
            if not positions:
                print("none")
            else:
                for symbol, info in positions.items():
                    print(
                        f"{symbol}: shares = {info['shares']}, "
                        f"avg_cost = {info['avg_cost']:.2f} "
                        f"cost_basis = {info['cost']:.2f} "
                    )
        elif choice == "5":
            print("Goodbye.")
            break
        elif choice == "6":
            migrate_json_to_db()
            transactions.clear()
            transactions.extend(load_transactions_from_db(Transaction))
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()