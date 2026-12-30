# Bedding: notes for AI agents

An assembly of separate objects that follow one control object. The pieces come from other repositories. `README.md` explains it to people. This file covers what you need to use or change it.

## Files

| File | What it is |
|---|---|
| `Bedding.blend` | The adjustable assembly |
| `Bedding - *.blend`, `Bedding made - *.blend`, `Bedding untidy - *.blend`, `Bedding green plaid - *.blend` | Ready-made, as plain meshes |
| `source/bedding.py` | Where every piece goes. **This is the master** |
| `source/finish.py` | Swaps the colours |
| `source/live.py` | Turns sizes into drivers. The same file is in our other assemblies |
| `source/build.py` | Rebuilds every `.blend` here |
| `asset.json` | The version, and which other repositories this needs, at the exact versions used. [Format](https://github.com/StoryUniverseStudio/asset-format) |

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Bedding.blend", link=False) as (src, dst):
    dst.collections = ["Bedding"]
bpy.context.scene.collection.children.link(dst.collections[0])
bedding = bpy.data.objects["Bedding"]
bedding["Rumpled"] = 1.2
bedding["Comforter colour"] = 1
bedding.update_tag()
bpy.context.view_layer.update()
```

- **Call `update_tag()`** after setting values from a script, or nothing moves.
- **Keep the folders** listed under `open` in `asset.json` beside this one, or its parts and materials are missing.
- Units are metres.

## What to rely on

- **Origin:** the **Bedding** empty is at the underside of the mattress, in the middle. The head is towards +X.
- **On [Dorm bed](https://github.com/StoryUniverseStudio/dorm-bed),** put it at the mattress height given there.
- **Collections:** named after the set, such as `Bedding untidy`. The empty inside is always `Bedding`.
- **Pieces:** `Bedding, comforter`, `Bedding, flat sheet`, `Bedding, fitted sheet`, `Bedding, pillow 1` and `Bedding, pillow 2`.

## Known traps

- **Everything is linked, not copied.** To change a part, change its own repository. Ready-made files here store only the shapes that no other file has.
- **To use it inside something else,** link its collection and make a library override, with `collection.override_hierarchy_create(scene, view_layer, do_fully_editable=True)`. Changed settings are then kept. To hide it, set or drive **Shown** on its control object. Drivers added to its other pieces are lost when the file is saved.
- **The sides hang about 12 cm past the mattress,** so leave room beside a wall.
- **Unused pieces are hidden, not deleted.** In `Bedding.blend`, drivers set `hide_render` and `hide_viewport`.
- **Two in one scene** need the second one's names, because Blender adds `.001`.
- **Drivers must stay simple,** or they stop working on other computers.

## Change it

1. To change the shape of a part, change that part's repository. To change what goes where, edit `source/bedding.py`.
2. Get every repository it needs with `asset_tool.py fetch bedding --build`.
3. Run `blender -b --factory-startup --python-exit-code 1 -P source/build.py`. It stops if any surface has gaps.
4. Check every colour, no pillows and two, and the narrowest and widest mattress.
5. Keep object, collection and setting names the same, because other scenes depend on them. If one has to change, make it a new major version.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.
