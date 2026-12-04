class Player:
    def __init__ (self, name, date, balance, networth, debt, turns):
        self.name = name
        self.date = date
        self.balance = balance
        self.networth = networth
        self.debt = debt
        self.turns = turns

    def get_balance(self): # Returns the player's current balance
        return self.balance

    def get_net_worth(self): # Returns the player's net worth
        return self.networth

    def get_debt(self): # Returns the player's current debt
        return self.debt

    def display_stats(self, window):
        stats = (
            f"Name: {self.name} | Day: {self.date} | "
            f"Balance: ${self.get_balance():,.2f} | "
            f"Net Worth: ${self.get_net_worth():,.2f} | "
            f"Debt: ${self.get_debt():,.2f} | Turns Left: {self.turns}")

        window.addnstr(1, 1, stats, window.getmaxyx()[1] - 2)