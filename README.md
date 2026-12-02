# Mystery Island: The Lost Lighthouse

A small text adventure written in Python. You wake up on a beach and must reach the Lighthouse before your energy runs out.

## How to run

    python main.py

## How to run the tests

    python -m unittest

## How to play

Commands: north, south, east, west (or n, s, e, w), take, search, inventory, quit.

## Rules

- You start with 5 energy. Every real move costs 1 energy.
- Moving in a direction with no path costs nothing.
- The lantern is in the Jungle and the rope is in the Cave. Picking items up is free.
- Entering the Cave without the lantern means you get lost and lose.
- You need the rope to cross the Old Bridge to the Lighthouse.
- The Swamp is a dead end east of the Jungle. Searching it once restores your energy fully.
- You win by reaching the Lighthouse. You lose if your energy hits 0 first.

## Map

Beach -> Jungle -> Cave -> Old Bridge -> Lighthouse (Swamp is east of the Jungle)

## Tech

Python 3, standard library only, tested with unittest.