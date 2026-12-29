# steal-the-spire

An unfinished text card game for the terminal, based on the game Slay the Spire.

**Status:** unfinished, and I'm not continuing it. It was my A-level project. The map maker works, but you can't play the game.

## What it does

The plan was to climb a tower, fighting enemies with a deck of cards. These parts are written:

- Making a random map, with several routes to the top.
- Cards, enemies, relics and potions.
- Fights, turn by turn.
- Drawing everything on the screen out of text.
- Saving and loading.

The main loop that joins it all together was never finished.

## How it's built

Python with an SQLite database, and no extra libraries.

| File | What it does |
|---|---|
| `stealTheSpire.py` | The main game code |
| `stealTheSpire.db` | An early database with three enemies in it |
| `mapGenPrototype.py` | Early test of making a map |
| `displayPrototype.py` | Early test of drawing the screen |
| `deckProcessingPrototype.py` | Early test of dealing cards |
| `databaseProcessingPrototype.py` | Early test of reading the database |

## How to run it

Each early test runs on its own, like this:

```
python mapGenPrototype.py
```

To see a full map from the main game, start `python` in this folder and run:

```python
import stealTheSpire as game
simple = game.generateBasicMap()
for line in game.returnMapAsContent(*game.createComplexMap(simple)):
    print(line)
```

## Notes to self

- I lost the original game file. `stealTheSpire.py` was copied out of my project report in December 2026, so there may be small copying mistakes. The last `pass` and its comment were added then.
- The full database is lost too. The game needs tables for cards, enemies, relics and potions, so fights won't run without it.
- Known bug: drawing a fight changes the starting positions of things on screen. The fix is to use `.copy()` on the position constants.
- Map key: `e` enemy, `E` elite enemy, `u` unknown, `c` chest, `s` shop, `r` rest, `b` boss.

## Credits

- Based on [Slay the Spire](https://www.megacrit.com/) by Mega Crit.
