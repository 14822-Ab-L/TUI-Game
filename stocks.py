import json
import random
from pathlib import Path

class Stock:
    """Store information about one stock."""

    def __init__(
        self,
        stock_name,
        avg_stock_price,
        stock_owned,
        rate_change,
        current_price,
        id
    ):
        self.stock_name = stock_name
        self.avg_stock_price = avg_stock_price
        self.stock_owned = stock_owned
        self.rate_change = rate_change
        self.current_price = current_price
        self.id = id


class Market:
    """Create and store the available stocks."""

    def __init__(self):
        names = (
            "Bombs R US",
            "Medicine INC",
            "Fast Cars 4 U",
            "AI Overlords",
            "Crypto Bros",
        )
        self.stock_list = {
            name: Stock(name, 0.0, 0, 0.0, float(random.randint(50, 100)), stock_id)
            for stock_id, name in enumerate(names, start=1)
        }


class StockLogic:
    """Handle trading, prices, cash and net worth."""

    def __init__(
        self,
        market,
        player,
        overdraft_limit=0.0
    ):
        self.market = market
        self.player = player
        self.overdraft_limit = overdraft_limit

    def trade(self, action, stock_name, quantity):
        """Buy or sell a specified number of shares."""

        if stock_name not in self.market.stock_list:
            return False, "Stock not found."

        if not isinstance(quantity, int) or quantity <= 0:
            return False, "Quantity must be a positive whole number."

        stock = self.market.stock_list[stock_name]
        price = stock.current_price

        if action == "buy":
            total_cost = price * quantity

            available_funds = self.player.balance + self.overdraft_limit

            if total_cost > available_funds:
                return False, "Insufficient funds."

            old_quantity = stock.stock_owned
            new_quantity = old_quantity + quantity

            # Calculate the weighted average purchase price.
            total_cost_basis = (
                old_quantity * stock.avg_stock_price
                + total_cost
            )

            stock.avg_stock_price = (
                total_cost_basis / new_quantity
            )

            stock.stock_owned = new_quantity
            self.player.balance -= total_cost

            return True, (
                f"Bought {quantity} shares of {stock_name}."
            )

        if action == "sell":
            if quantity > stock.stock_owned:
                return False, "Not enough shares to sell."

            total_sale = price * quantity

            stock.stock_owned -= quantity
            self.player.balance += total_sale

            # Reset the average price if no shares remain.
            if stock.stock_owned == 0:
                stock.avg_stock_price = 0.0

            return True, (
                f"Sold {quantity} shares of {stock_name}."
            )

        return False, "Invalid action. Use 'buy' or 'sell'."

    def update_Stock(self, changes=None):
        """Apply percentage changes to stock prices.

        Example:
            {"Bombs R US": 10} increases that stock by 10%.
        """

        if changes is None:
            changes = {}

        for name, stock in self.market.stock_list.items():
            old_price = stock.current_price
            percentage_change = changes.get(name, 0.0)

            new_price = old_price * (
                1 + percentage_change / 100
            )

            # Temporary minimum stock price.
            stock.current_price = max(0.01, new_price)

            # Calculate the actual percentage change.
            stock.rate_change = self.calc_Stock(
                old_price,
                stock.current_price
            )

    @staticmethod
    def calc_Stock(old_price, new_price):
        """Calculate percentage change between two prices."""

        if old_price <= 0:
            return 0.0

        return (
            (new_price - old_price) / old_price
        ) * 100

    def net_worth(self):
        """Calculate cash plus stock value minus debt."""

        holdings_value = sum(
            stock.stock_owned * stock.current_price
            for stock in self.market.stock_list.values()
        )

        self.player.networth = (self.player.balance + holdings_value - self.player.debt)

        return self.player.networth

    def random_market_changes(self):
        """Generate random percentage changes for all stocks."""

        changes = {}

        for stock_name in self.market.stock_list:
            changes[stock_name] = random.randint(-10, 10)

        return changes

    def story_market_changes(self):
        """Return rolled market changes and three headlines for one round."""
        story_path = Path(__file__).with_name("stories.json")
        with story_path.open(encoding="utf-8") as story_file:
            data = json.load(story_file)

        market_stories = data["stories"] + data.get("complex_stories", [])
        selected_stories = random.sample(market_stories, 2)
        neutral_story = random.choice(data["random_stories"])

        changes = {}
        for story in selected_stories:
            if "effects" in story:
                for stock_name, bounds in story["effects"].items():
                    if stock_name in self.market.stock_list:
                        changes[stock_name] = (
                            changes.get(stock_name, 0)
                            + random.randint(bounds["min"], bounds["max"])
                        )
            else:
                stock = next(
                    stock for stock in self.market.stock_list.values()
                    if stock.id == story["stock_id"]
                )
                changes[stock.stock_name] = (
                    changes.get(stock.stock_name, 0)
                    + story["effect_percent"]
                )

        for name in self.market.stock_list:
            changes.setdefault(name, random.randint(-30, 30))

        return changes, [
            selected_stories[0]["content"],
            selected_stories[1]["content"],
            neutral_story["content"],
        ]
