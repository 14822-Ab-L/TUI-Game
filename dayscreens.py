def day_screen(window, day_number, day_name):
    window.clear()
    window.border()
    window.addstr(2, 10, f"Day {day_number}: {day_name}")
    window.addstr(4, 10, "Press any key to continue...")
    window.refresh()
    window.timeout(-1)
    window.getch()  # Wait for user input before proceeding
