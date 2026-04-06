# Poker Table Manager (Tkinter)

A desktop Texas Hold'em session manager built with Python and Tkinter.

This app helps you run a poker table manually by tracking:
- Player balances
- Blinds
- Current bets
- Main pot
- Turn order
- Folded players

It is designed for live table management, not for dealing cards or auto-evaluating hands.

## Features

- Add players with a starting stack of `10,000`
- Start hands with automatic blind posting:
  - Small blind: `500`
  - Big blind: `1,000`
- Dealer rotates each hand
- Per-player actions:
  - Call
  - Raise
  - Fold
  - Declare Winner
- Pot and bet tracking in real time
- Royal flush image preview (`royal_flush.png`)

## Project Files

- `poker.py` - main application (Tkinter GUI)
- `royal_flush.png` - image shown in the sidebar

## Requirements

- Python 3.8+
- Tkinter (usually included with standard Python installs)

## Run

From the project folder:

```powershell
python poker.py
```

If `python` is not recognized on your machine, try:

```powershell
py poker.py
```

## How To Use

1. Click **+ ADD PLAYER** to add at least 2 players.
2. Click **START HAND** to begin a hand.
3. The app assigns roles and posts blinds automatically.
4. The highlighted player is the active turn.
5. Use **CALL**, **RAISE**, or **FOLD** during turns.
6. Click **WINNER** on the winning player to award the pot and end the hand.
7. Start the next hand.

## Notes

- This is a table manager, not a complete poker engine.
- It does not deal cards, enforce full betting-round completion, or evaluate hand strength.
- Players cannot be added while a hand is in progress.

## Possible Next Improvements

- Add side-pot support and all-in handling
- Add full betting-round validation (pre-flop/flop/turn/river)
- Add save/load session state
- Add hand history export
- Add keyboard shortcuts and better error messaging
