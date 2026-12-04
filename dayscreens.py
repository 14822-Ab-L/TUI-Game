def day_screen(window, day_number, day_name):
    window.clear()
    window.border()
    window.addstr(2, 10, f"Day {day_number}: {day_name}")
    window.addstr(4, 10, "Press any key to continue...")
    window.refresh()
    window.timeout(-1)
    window.getch()  # Wait for user input before proceeding


def end_screen(window, player):
    """Show the final result centered inside the window border."""
    if player.networth > 0:
        message = f"Congratulations {player.name}, you're rich!"
    else:
        message = f"Sorry {player.name}, you're broke! :("

    score = f"Your score: ${player.networth:,.2f}"
    prompt = "Press any key to exit..."
    height, width = window.getmaxyx()
    middle_row = height // 2

    window.clear()
    window.border()
    window.addstr(middle_row - 2, max(1, (width - len(message)) // 2), message)
    window.addstr(middle_row, max(1, (width - len(score)) // 2), score)
    window.addstr(middle_row + 2, max(1, (width - len(prompt)) // 2), prompt)
    window.refresh()
    window.timeout(-1)
    window.getch()  # Wait for user input before exiting
