# Sketcher Cartridge

Notes and tools for the lesson cartridges of the smART Sketcher 2.0 projector: what
is stored on one, how to read it, and (the goal) how to write a card of your own
drawings that the projector will play.

This is a companion to [Open Sketcher](https://github.com/travisreed-dfw/smart-sketcher-open), the app that sends
pictures to the projector over Bluetooth. Cartridge work lives here because it is
outside that app's scope.

Not affiliated with, or endorsed by, the maker of the smART Sketcher 2.0.

## Status

| | |
|---|---|
| Read a card and write out its pictures | works (`tools/decode.py`), with known gaps |
| Storage format | mostly understood: see [docs/FORMAT.md](docs/FORMAT.md) |
| Write a card the projector accepts | not attempted |
| Mac app | not started |

## Ground rules

- **No maker artwork in this repository.** No card images, no extracted pictures, no
  screenshots of them. `.gitignore` blocks the usual file types. Read the cartridge
  you own, on your own machine.
- **Never write to an original cartridge.** Experiments go on a spare microSD card.
- Every statement in the docs says whether it was seen or guessed.

## Reading a card

1. Open the cartridge (two screws) and take out the microSD card.
2. Put it in an SD adapter with the lock switch on, then in a card reader. macOS says
   the disk is not readable; choose Ignore.
3. Find it with `diskutil list external`, then copy it (replace `N`):

   ```sh
   sudo dd if=/dev/rdiskN of=cartridge.img bs=1m
   ```

4. `python3 tools/decode.py cartridge.img pictures`

## Next steps

1. Does the projector accept an exact copy on a different microSD card? (Answers
   whether the card itself is checked.)
2. Change one picture in the copy. Does it show? (Answers whether there is a checksum.)
3. Work out the animation records and the unexplained header fields.
4. A writer: pictures in, card image out.
5. The Mac app around both.

## Licence

MIT, see [LICENSE](LICENSE). That covers the notes and tools here, not the contents of
any cartridge.
