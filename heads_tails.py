import curses
import random


COIN_FACES = {
    "Heads": [
        " .-------. ",
        "/         \\",
        "|    H    |",
        "\\         /",
        " '-------' ",
    ],
    "Tails": [
        " .-------. ",
        "/         \\",
        "|    T    |",
        "\\         /",
        " '-------' ",
    ],
}


def headsntails(window):
    """Let the player choose a side, flip a coin, and return whether they won."""
    curses.noecho()
    curses.curs_set(0)
    window.clear()
    window.border()
    window.addstr(2, 10, "Pick your side:")
    window.addstr(4, 10, "[H] Heads    [T] Tails")
    window.refresh()

    # Added Wait for a valid choice before starting the flip.
    window.timeout(-1)

    # Wait for a valid choice before starting the flip.
    while True:
        key = window.getch()
        if key in (ord("h"), ord("H")):
            choice = "Heads"
            break
        elif key in (ord("t"), ord("T")):
            choice = "Tails"
            break

    def draw_coin(face, heading):
        window.erase()
        window.border()
        window.addstr(2, 10, heading)
        for row, line in enumerate(COIN_FACES[face], start=4):
            window.addstr(row, 10, line)
        window.addstr(10, 10, f"You picked: {choice}")
        window.refresh()

    # Alternate the faces and gradually slow down the animation.
    for frame in range(12):
        face = "Heads" if frame % 2 == 0 else "Tails"
        draw_coin(face, "Flipping...")
        curses.napms(50 + frame * 15)

    # The animation does not determine the outcome: each side has a 50% chance.
    result = random.choice(["Heads", "Tails"])
    won = choice == result
    reward = 300 if won else 100 # Calculate the reward
    draw_coin(result, f"Result: {result}")
    window.addstr(12, 10, "You win!" if won else "You lose!")
    window.addstr(13, 10, "+300$" if won else "+100$")
    window.addstr(14, 10, "Press any key to continue...")
    window.refresh()
    curses.flushinp()  # Discard keys pressed during the animation.
    window.getch()
    window.timeout(100)  # Restore dashboard timeout

    return reward
