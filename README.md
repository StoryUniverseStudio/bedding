# Bedding

An adjustable set of dorm bedding for Blender: comforter, sheets and pillows, ready to lie on a bed.

![Four beds made up with plaid, burgundy, striped and green bedding](images/preview.jpg)

- **Made or slept in:** neat, rumpled or crooked, with one setting each
- **Six comforters and four sheets:** plaid, stripes and plain colours
- **Fits the mattress** you choose
- **Every piece is separate:** comforter, flat sheet, fitted sheet and pillows
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds, built when you need them
- **CC0:** free for anything, with no credit needed

## Quick start

The parts and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/bedding
python3 asset-format/asset_tool.py fetch bedding
```

Then link or append the **Bedding** collection from `Bedding.blend`. It has no scripts inside.

Move or turn it with the **Bedding** empty, which goes at the underside of the mattress. Made and tested in Blender 5.3. Older versions haven't been tested.



## Changing it

Open `Bedding.blend`, select the **Bedding** empty and change its custom properties:

| Setting | What it does | Range |
|---|---|---|
| Mattress length, Mattress width, Mattress height | The mattress it should fit | 1.80 to 2.20 m, 0.75 to 1.55 m, 0.10 to 0.35 m |
| Turned back | How much of the comforter is folded down | 0.30 to 1.60 m |
| Rumpled | From smooth to slept in | 0 to 1.5 |
| Crooked | How far from straight, either way | -1 to 1 |
| Comforter thickness | Where it's fullest | 20 to 80 mm |
| Pillows | How many | 0 to 2 |
| Comforter colour | The pattern or plain colour on top | 0 navy plaid, 1 green plaid, 2 blue stripes, 3 burgundy, 4 grey, 5 cream |
| Sheet colour | Sheets and pillowcases | 0 white, 1 light blue, 2 cream, 3 grey |

- **There's no mattress inside.** The fitted sheet is a closed shape, so none is needed. If you add one, make it about 15 mm smaller each way.
- **It doesn't fall by itself.** Cloth isn't simulated, so it won't notice other things on the bed.



## Where the design comes from

The comforter follows a [common twin XL set](https://www.wayfair.com/bed-bath/pdp/dormco-8-piece-freshman-college-dorm-bedding-package-w001769777.html), 68 × 90 inches, on a twin XL mattress. The folds, thickness and colours were made by eye.

## What it's made from

| Part | Repository |
|---|---|
| Comforter and flat sheet | [Bed cover](https://github.com/StoryUniverseStudio/bed-cover) |
| Pillows | [Pillow](https://github.com/StoryUniverseStudio/pillow) |
| Fitted sheet | [Mattress](https://github.com/StoryUniverseStudio/mattress), in cotton |
| Fabric | [Cotton fabric](https://github.com/StoryUniverseStudio/cotton-fabric) |

## Rebuilding it

You only need this if you change the design. The bedding is described in one file, `Bedding.json`, which lists its settings, its parts and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch bedding --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "bedding/Bedding.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Bedding made:Standard"`, or leave out `--make` to build everything.

| Set | What's different |
|---|---|
| Bedding | Navy plaid, folded half back, one pillow |
| Bedding made | Burgundy, neat, two pillows |
| Bedding untidy | Blue stripes, pushed back and crooked, two pillows |
| Bedding green plaid | Green plaid with cream sheets |

They have about 600,000 faces at Hero, 50,000 at Standard and 3,000 at Background.

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.4.0/RECIPES.md).

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None. Nothing here uses any image files.

[Dorm bed](https://github.com/StoryUniverseStudio/dorm-bed) and [Mattress](https://github.com/StoryUniverseStudio/mattress) are made to go with it.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the recipe, the parts and the program that builds it, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.1.4:** now lists Mattress 1.1.1. It looks and works the same as before
- **2.1.3:** now lists Cotton fabric 1.1.0, which adds fabrics for clothes. The bedding is the same
- **2.1.2:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.1.1:** now lists Mattress 1.0.1. The Blender files are the same
- **2.1.0:** the recipe says where each part comes from. The tooltip of a setting with a fixed set of choices now lists them. It looks and works the same as before
- **2.0.0:** now built from a recipe, `Bedding.json`, instead of its own scripts. The ready-made files are no longer stored here, because the recipe can build them. The adjustable bedding looks and works the same. The old files and scripts are in version 1.1.0
- **1.1.0:** links to its parts instead of holding copies, so it needs their folders beside it too. Settings can now be changed where it is linked into another file. New **Shown** setting, which hides everything. It looks the same as before
- **1.0.0:** first version
