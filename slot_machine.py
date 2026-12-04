
import curses
import random

SYMBOLS = {
    "CHERRY": [
        "   _   ",
        "  / \\  ",
        " () () "
    ],

    "LEMON": [
        ' .-"-. ',
        "(     )",
        ' `"-"` '
    ],

    "BELL": [
        "  .-.  ",
        " /   \\ ",
        "'-(_)-'"
    ],

    "STAR": [
        "  / \\  ",
        "<     >",
        "  \\ /  "
    ],

    "7": [
        " ____ ",
        "    /  ",
        "   /   "
    ],
}


def calculate_payout(reels):
    """Calculate the slot machine payout."""

    if reels[0] == reels[1] == reels[2]:
        if reels[0] == "7":
            return 5000
        return 1000

    if reels[0] == reels[1] or reels[0] == reels[2] or reels[1] == reels[2]:
        return 250

    return 0


def slotmachine(window, player):
    """Give the player three slot machine spins."""

    ENTRY_FEE = 500
    
    curses.noecho()
    curses.curs_set(0)
    window.timeout(-1)

    # Check whether the player can afford the entry fee
    if player.balance < ENTRY_FEE:
        window.clear()
        window.border()
        window.addstr(4, 5, "Not enough money!")
        window.addstr(6, 5, f"Entry fee: ${ENTRY_FEE}")
        window.addstr(8, 5, "Press any key to continue...")
        window.refresh()
        window.getch()
        window.timeout(100)

        return None

    # Deduct entry fee from player balance
    player.balance -= ENTRY_FEE

    total_winnings = 0

    def draw_reels(reels, heading, spin_number):
        window.erase()
        window.border()

        window.addstr(2, 5, "STONKS SLOT MACHINE")
        window.addstr(4, 5, heading)
        window.addstr(5, 5, f"Spin {spin_number} of 3")

        # Draw top border
        window.addstr(7, 5, "+-------+-------+-------+")

        # Draw ASCII symbols
        for row in range(3):
            line = "|"

            for symbol in reels:
                line += SYMBOLS[symbol][row] + "|"

            window.addstr(8 + row, 5, line)

        # Draw bottom border
        window.addstr(11, 5, "+-------+-------+-------+")

        window.refresh()

    # Give the player three spins
    for spin in range(1, 4):

        # Animate the reels
        for frame in range(15):
            reels = [
                random.choice(list(SYMBOLS)),
                random.choice(list(SYMBOLS)),
                random.choice(list(SYMBOLS))
            ]

            draw_reels(reels, "SPINNING...", spin)
            curses.napms(80 + frame * 20)

        # Generate final spin result
        reels = [
            random.choice(list(SYMBOLS)),
            random.choice(list(SYMBOLS)),
            random.choice(list(SYMBOLS))
        ]

        payout = calculate_payout(reels)
        total_winnings += payout

        draw_reels(reels, "RESULT!", spin)

        if payout == 8000:
            result = "JACKPOT! THREE 7s!"
        elif payout == 3000:
            result = "THREE MATCHING SYMBOLS!"
        elif payout == 750:
            result = "TWO MATCHING SYMBOLS!"
        else:
            result = "NO MATCH!"

        window.addstr(12, 5, result)
        window.addstr(14, 5, f"Spin winnings: ${payout:,}")
        window.addstr(16, 5, f"Total winnings: ${total_winnings:,}")
        window.refresh()

        curses.napms(1200)

    window.addstr(19, 5, "Three spins completed!")
    window.addstr(20, 5, "Press any key to continue...")
    window.refresh()

    curses.flushinp()
    window.getch()

    window.timeout(100)

    return total_winnings