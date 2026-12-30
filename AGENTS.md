# Bedding: notes for AI agents

An assembly of separate objects that follow one control object. The pieces come from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about the bedding.

## Files

| File | What it is |
|---|---|
| `Bedding.json` | The recipe: every setting, part and position. **This is the master** |
| `Bedding.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Origin:** the **Bedding** empty is at the underside of the mattress, in the middle. The head is towards +X.
- **On [Dorm bed](https://github.com/StoryUniverseStudio/dorm-bed),** put it at the mattress height given there.
- **Collections:** `Bedding`. Ready-made versions are named after themselves, such as `Bedding untidy`. The empty inside is always `Bedding`.
- **Pieces:** `Bedding, comforter`, `Bedding, flat sheet`, `Bedding, fitted sheet`, `Bedding, pillow 1` and `Bedding, pillow 2`.

## Known traps

- **The sides hang about 12 cm past the mattress,** so leave room beside a wall.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.
- **Unused pieces are hidden, not deleted.** In `Bedding.blend`, drivers set `hide_render` and `hide_viewport`.

## Change it

Edit `Bedding.json`, then follow the shared guide. Check every colour, no pillows and two, and the narrowest and widest mattress.
