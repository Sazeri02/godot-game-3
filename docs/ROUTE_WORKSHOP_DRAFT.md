# Route workshop prototype

This branch preserves an unfinished editor experiment. The playable release is on [windows-playtest](https://github.com/Sazeri02/godot-game-3/tree/windows-playtest) and the shipped project lives on [main](https://github.com/Sazeri02/godot-game-3/tree/main). There is no player-facing entry point to the editor on this branch.

- [Route book](../game/play/route_book.gd) stores seven editable layouts, validates the local file and offers undo and redo. Its custom runs keep time and horn scores apart from career progress.
- [Roadside displays](../game/play/parade.gd) place the models and cue their existing actions. On quiet deliveries the brace replaces the horn.
- [Scale preview](../game/play/route_table.gd) is a draft. It still needs visual review, input, menu integration, the picker and return flow.
- The [journey](../game/play/journey.gd) can already load a custom job. A future UI needs to call the book's record function for these drives and show a custom receipt.

Run these from the repository root with a Godot 4.8 executable. The tests create their own data.

```sh
godot4.8 --headless --path game --import
godot4.8 --headless --path game -s res://tests/route_book.gd
godot4.8 --headless --path game -s res://tests/parade.gd
godot4.8 --headless --path game -s res://tests/parade.gd -- models
```

The last check places all 1,500 models in batches on roadside stands, triggers available actions and checks their transforms. It does not judge the appearance of arbitrary combinations.
