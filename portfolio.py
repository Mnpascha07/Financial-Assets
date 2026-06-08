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
    
    def positions(self):

        pos = {}

        for t in self.transactions:
            symbol = t.symbol
            shares = float(t.shares)
            price = float(t.price)
            
            if symbol not in pos:
                pos[symbol] = {"shares": 0.0, "cost": 0.0}

            if t.kind.lower() == "buy":
                pos[symbol]["shares"] += shares
                pos[symbol]["cost"] += shares * price
            elif t.kind.lower() == "sell":
                current_shares = pos[symbol]["shares"]
                current_cost = pos[symbol]["cost"]
                

                if current_shares < shares:
                    raise ValueError(f"Cannot sell {shares} shares of {symbol}; only {current_shares} shares owned.")

                avg_cost = current_cost / current_shares
                pos[symbol]["shares"] -= shares
                pos[symbol]["cost"] -= shares * avg_cost

            else:
                print("BAD KIND:", repr(t.kind), "in transaction:", t.to_dict() if hasattr(t, "to_dict") else t)
                raise ValueError("Transaction kind must be 'buy' or 'sell'")
        for symbol in pos:
            s = pos[symbol]["shares"]
            c = pos[symbol]["cost"]
            pos[symbol]["avg_cost"] = (c / s) if s > 0 else 0.0

        return pos
    
    def realized_gain(self):
        realized = 0.0
        pos = {}

        for t in self.transactions:
            symbol = t.symbol
            shares = float(t.shares)
            price = float(t.price)
            kind = t.kind.strip().lower()

            if symbol not in pos:
                pos[symbol] = {"shares": 0.0, "cost": 0.0}
            
            if kind == "buy":
                pos[symbol]["shares"] += shares

        return realized
                            
