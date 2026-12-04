import curses
import dayscreens
import heads_tails
import slot_machine
from news import NewsBanner

from timeline import Timeline


headings = [
    ("Stocks", 2),
    ("Buy/Sell", 20),
    ("Owned", 40),
    ("Average buy price", 60),
    ("Current price", 80),
    ("Change last turn", 100)
]

stock_buy = [
    "+ || -",
    "+ || -",
    "+ || -",
    "+ || -",
    "+ || -"
]

stories = [
    "Market opens cautiously after overnight trading",
    "Bombs R Us announces a surprise product launch",
    "Local cat rescued from tree; shares remain unchanged",
    "Analysts recommend watching the medical sector",
]

news_banner = NewsBanner(stories, row=13, left=2, right=2)



end_game_button = [
    "END DAY"
]

LOGO_ART = r'''
   _______________  _   ____ __    __  ______    ____  __ __ ____________
  / ___/_  __/ __ \/ | / / //_/   /  |/  /   |  / __ \/ //_// ____/_  __/
  \__ \ / / / / / /  |/ / ,<     / /|_/ / /| | / /_/ / ,<  / __/   / /
 ___/ // / / /_/ / /|  / /| |   / /  / / ___ |/ _, _/ /| |/ /___  / /
/____//_/  \____/_/ |_/_/ |_|  /_/  /_/_/  |_/_/ |_/_/ |_/_____/ /_/
'''.strip('\n')


def draw_text(window, row, column, text, attributes=0):
    """Safely draw text within the terminal window."""
    height, width = window.getmaxyx()

    if 0 <= row < height and 0 <= column < width - 1:
        available_width = width - column - 1

        window.addnstr(
            row,
            column,
            str(text),
            available_width,
            attributes
        )



def draw_logo(window, row, column):
    """Draw the original logo, including its built-in outline and depth."""
    for offset, line in enumerate(LOGO_ART.splitlines()):
        draw_text(window, row + offset, column, line)


def stocks(stock_list, window, start_row, start_col):
    """Display a list of strings in the window."""
    for index, string in enumerate(stock_list):
        draw_text(window, start_row + index, start_col, string)


def stats(stats_list, window, start_row, start_col):
    """Display the player statistics."""
    stats_line = " | ".join(stats_list)

    draw_text(window, start_row, start_col, stats_line)


def draw_headings(headings, window, row):
    """Display the column headings."""
    for label, column in headings:
        draw_text(window, row, column, label)


def stockbuy(stock_buy, window, start_row, start_col):
    """Display the buy and sell placeholders."""
    for index, string in enumerate(stock_buy):
        draw_text(window, start_row + index, start_col, string)


def stocknames(stock_list, window, start_row, start_col):
    """Display stock names from Stock objects."""
    for index, stock in enumerate(stock_list):
        draw_text(window, start_row + index, start_col, stock.stock_name)


def stockown(stock_list, window, start_row, start_col):
    """Display the number of shares owned."""
    for index, stock in enumerate(stock_list):
        draw_text(window, start_row + index, start_col, f": {stock.stock_owned}")


def stockavg(stock_list, window, start_row, start_col):
    """Display the average purchase price."""
    for index, stock in enumerate(stock_list):
        draw_text(window, start_row + index, start_col, f": ${stock.avg_stock_price:.2f}")


def stockcurrent(stock_list, window, start_row, start_col):
    """Display the current stock price."""
    for index, stock in enumerate(stock_list):
        draw_text(window, start_row + index, start_col, f": ${stock.current_price:.2f}")


def stocklast(stock_list, window, start_row, start_col):
    """Display the price change from the previous turn."""
    for index, stock in enumerate(stock_list):
        draw_text(window, start_row + index, start_col, f": {stock.rate_change:+.2f}%")




def endgamebutton(end_game_button, window, start_row, start_col, selected=False):
    """Draw a padded end-day button and highlight its face when selected."""
    height, width = window.getmaxyx()
    inner_width = 23
    button_height = 7 if height >= start_row + 8 else 3
    border = "+" + "-" * inner_width + "+"
    draw_text(window, start_row, start_col, border)
    for offset in range(1, button_height - 1):
        label = end_game_button[0] if offset == button_height // 2 else ""
        face = label.center(inner_width)
        draw_text(window, start_row + offset, start_col, f"|{face}|")
        if selected:
            draw_text(
                window, start_row + offset, start_col + 1,
                face, curses.A_REVERSE
            )
    draw_text(window, start_row + button_height - 1, start_col, border)


def draw_dashboard(
    window,
    market,
    logic,
    selected_stock=0,
    selected_action="buy",
    trade_indicators=None
):
    """Draw the dashboard and highlight the selected control."""

    window.erase()
    window.box()

    stock_list = list(market.stock_list.values())

    logic.player.display_stats(window)

    stocknames(stock_list, window, start_row=5, start_col=2)
    stockbuy(stock_buy, window, start_row=5, start_col=20)
    stockown(stock_list, window, start_row=5, start_col=40)
    stockavg(stock_list, window, start_row=5, start_col=60)
    stockcurrent(stock_list, window, start_row=5, start_col=80)
    stocklast(stock_list, window, start_row=5, start_col=100)

    if trade_indicators is None:
        trade_indicators = [""] * len(stock_list)

    for index, indicator in enumerate(trade_indicators):
        draw_text(
            window,
            5 + index,
            32,
            indicator
        )

    draw_headings(headings, window, row=3)
    news_banner.draw(window)


    endgamebutton(
        end_game_button,
        window,
        start_row=20,
        start_col=5,
        selected=selected_stock == len(stock_list)
    )
    height, width = window.getmaxyx()
    logo_lines = LOGO_ART.splitlines()
    logo_width = max(map(len, logo_lines))
    logo_column = 32
    if height >= 21 + len(logo_lines) and width >= logo_column + logo_width + 3:
        draw_logo(window, row=20, column=logo_column)
    elif height >= 23 and width >= 47:
        draw_text(window, 21, logo_column, "STONK MARKET")

    if selected_stock < len(stock_list):
        row = 5 + selected_stock
        column = 20 if selected_action == "buy" else 25
        label = "+" if selected_action == "buy" else "-"

        height, width = window.getmaxyx()

        if 0 <= row < height - 1 and 0 <= column < width - 1:
            try:
                window.addstr(row, column, label, curses.A_REVERSE)
            except curses.error:
                pass

    window.refresh()

def choose_minigame(window):
    """Draw the mini-game menu and allow the player to choose a mini-game."""

    window.clear()
    window.border()

    window.addstr(2, 5, "DAY COMPLETE!")
    window.addstr(4, 5, "Choose a mini-game:")
    window.addstr(7, 5, "[H] Heads or Tails")
    window.addstr(9, 5, "[S] Slot Machine")

    window.refresh()
    window.timeout(-1)

    while True:
        key = window.getch()

        if key in (ord("h"), ord("H")):
            window.timeout(100)
            return "heads"

        elif key in (ord("s"), ord("S")):
            window.timeout(100)
            return "slots"

def run_dashboard(window, market, logic):
    """Handle keyboard input and run the trading dashboard."""

    selected_stock = 0
    selected_action = "buy"
    stock_names = list(market.stock_list.keys())

    end_day_index = len(stock_names)

    timeline = Timeline(
        total_turns=logic.player.turns,
        current_turn=0
    )

    trade_indicators = [""] * len(stock_names)
    trade_message = ""

    window.timeout(100)

    pending_changes, headlines = logic.story_market_changes()
    news_banner.set_notices(["  ||  ".join(headlines)])

    while True:
        news_banner.update()
        draw_dashboard(
            window,
            market,
            logic,
            selected_stock,
            selected_action,
            trade_indicators
        )

        height, width = window.getmaxyx()

        if height > 20 and width > 3:
            window.addnstr(
                19,
                2,
                trade_message.ljust(width - 3),
                width - 3
            )
            window.refresh()

        key = window.getch()

        if key in (ord("q"), ord("Q")):
            break

        elif key == curses.KEY_UP:
            selected_stock = (
                selected_stock - 1
            ) % (len(stock_names) + 1)

        elif key == curses.KEY_DOWN:
            selected_stock = (
                selected_stock + 1
            ) % (len(stock_names) + 1)

        elif key == curses.KEY_LEFT:
            selected_action = "buy"

        elif key == curses.KEY_RIGHT:
            selected_action = "sell"

        elif key in (curses.KEY_ENTER, 10, 13):

            if selected_stock == end_day_index:

                if timeline.turns_left() <= 0:
                    trade_message = "No turns remaining."

                else:

                    # Let the player choose one of the mini-games.
                    while True:
                        selected_minigame = choose_minigame(window)

                        if selected_minigame == "heads":
                            reward = heads_tails.headsntails(window)
                            logic.player.balance += reward
                            break
                        
                        elif selected_minigame == "slots":
                            total_winnings = slot_machine.slotmachine(window, logic.player)

                            # Return# Return to the mini-game menu if the player cannot afford the entry fee.

                            if total_winnings is None:
                                continue

                            logic.player.balance += total_winnings
                            break

                # Recalculate player net worth
                logic.net_worth()

                # Advance the day after completing a mini-game
                if timeline.advance_day(logic.player):

                    # Apply the effects of the headlines shown during this turn.
                    logic.update_Stock(pending_changes)

                    # Recalculate player net worth
                    logic.net_worth()

                    if logic.player.turns > 0:
                        # Prepare headlines and their effects for the next turn.
                        pending_changes, headlines = logic.story_market_changes()

                    # Scroll all three headlines in the same ticker
                    news_banner.set_notices(["  ||  ".join(headlines)])
                    news_banner.current_pos = 0

                    if logic.player.turns == 0:
                        dayscreens.end_screen(window, logic.player)
                        return

                    else:
                        dayscreens.day_screen(
                            window,
                            timeline.current_turn + 1,
                            "The Market Continues"
                        )

                        # Restore dashboard input behaviour
                        window.timeout(100)

                        trade_message = (
                            f"Advanced to {logic.player.date}. "
                            f"{logic.player.turns} turns remaining."
                        )

                else:
                    trade_message = "No turns remaining."

            else:
                stock_name = stock_names[selected_stock]

                success, message = logic.trade(
                    selected_action,
                    stock_name,
                    1
                )

                trade_message = message

                if success:
                    if selected_action == "buy":
                        trade_indicators[selected_stock] = "↑"
                    else:
                        trade_indicators[selected_stock] = "↓"
