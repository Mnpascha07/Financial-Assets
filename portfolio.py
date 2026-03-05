class Portfolio:

    def __init__(self, transactions):
        self.transactions = transactions

    def holdings(self):
        """returns a dictionary
        {
            "AAPL": 10,
            "GOOG": 5,
            ...
        }
        """
        holdings = {}

        for t in self.transactions:
            symbol = t.symbol
            shares = t.shares


            if symbol not in holdings:
                holdings[symbol] = 0.0

            if t.kind.lower() == "buy":
                holdings[symbol] += shares
            elif t.kind.lower() == "sell":
                holdings[symbol] -= shares
        
        return holdings
    