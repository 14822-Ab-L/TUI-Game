# Stonks Game

A terminal stock-trading game built in Python using `curses`. Trade shares,
follow market news, and play mini-games across ten days to finish with a
positive net worth.

## Requirements

- Python **3.10 or higher** with the `curses` module available.
- An interactive terminal on Linux, macOS, or WSL.
- A terminal window at least **120 columns wide and 30 rows high** so the full
  dashboard is visible. Keep the terminal at this size or larger while playing.

The game uses Python's standard library; no third-party Python packages are
required when `curses` is available. Native Windows Python does not include
`curses`; use a Linux environment such as WSL to run this version.

The project requires a text user interface (TUI), implemented here with
`curses`, and use of a Python linter. See the linting instructions below.

## Running the game

From the project directory, run:

```bash
python3 --version
python3 main.py
```

Check that the version is 3.10 or higher. If `python3` points to an older
version, use your installed newer interpreter instead, for example
`python3.14 main.py`.

Enter your first name, then follow the prompts to reach the trading dashboard.
Use a short name so it fits on the game screens.

## Objective

You start on Day 1 with **$1,000 cash**, **$10,000 debt**, and **10 days** to trade.
Your starting net worth is therefore **-$9,000**.

Your score is calculated as:

```text
Net worth = cash + current value of owned shares - debt
```

Finish the tenth day with a net worth above zero to win. Debt is deducted from
your score automatically; there is no separate repayment control.

## Controls

| Key | Action |
| --- | --- |
| Up / Down arrows | Select a stock or the END DAY button |
| Left arrow | Select buy (+) |
| Right arrow | Select sell (-) |
| Enter | Buy or sell one share, or activate END DAY |
| Q | Quit from the trading dashboard |
| H / S | Choose Heads or Tails / Slot Machine from the mini-game menu |
| H / T | Choose heads / tails in the coin game |

Other screens display a prompt when a key press is needed to continue.

## Trading and daily news

Trade shares in five fictional companies: Bombs R US, Medicine INC, Fast Cars
4 U, AI Overlords, and Crypto Bros.

- Each trade buys or sells one share. You can make multiple trades in a day.
- Buying requires enough cash; selling requires shares you already own.
- The dashboard shows your holdings, average purchase price, current price,
  and the previous day's percentage change.
- The scrolling news contains a positive company story, a negative company
  story, and a neutral headline. The company stories affect prices when you
  end the day; other stocks also receive random price changes.
- Select END DAY and complete a mini-game to advance. After the final day,
  the game displays your result and score, including the value of unsold shares.

## Mini-games

### Heads or Tails

Choose a side of the coin. A correct guess awards **$300**; an incorrect guess
still awards **$100**. There is no entry fee.

### Slot Machine

Pay **$500** for three spins. If you cannot afford the entry fee, return to the
menu and choose Heads or Tails.

| Result per spin | Payout |
| --- | --- |
| Three 7s | $5,000 |
| Three other matching symbols | $1,000 |
| Exactly two matching symbols | $250 |
| No matching symbols | $0 |

Winnings from all three spins are added to your cash after the mini-game.

## Linting

The project requires use of a Python linter to check the source files.
A linter is a development tool and is not needed to play the game.

## Known limitations

- Small terminal windows and very long player names can cause display errors.
- Progress is not saved when you exit.

## Authors

Created by **Tyren Howarth, Albert Liang, and Cale Dawson**.
