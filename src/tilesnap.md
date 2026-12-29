title: TileSnap
line: Paint 3D worlds from any tileset
needs: Blender 4.2 LTS or newer · Windows, macOS and Linux
cover: tilesnap

## Start here

Pick tiles from a picture and click them into the 3D view. TileSnap builds real geometry with the texture on it while you paint, without modeling or unwrapping.

!film tilesnap-shrine.mp4 | A shrine by the sea, built from one tileset

### Install

1. In Blender open **Edit > Preferences > Get Extensions**. In the menu at the top right choose **Install from Disk…** and pick the `tilesnap` zip. Don't unpack it.
2. In the 3D Viewport press `N` and open the **Tileset** tab.

### What the files are

| File | What it is |
|---|---|
| `tilesnap-0.1.0.zip` | The add-on. This is all you need to start. |
| `TileSnap_Free_Tilesets.zip` | 20 tilesets to build with. Unpack it anywhere, for example in your Documents folder. [What is in it](#the-20-tilesets) |
| `tilesnap_mcp-0.1.0.zip` | Only for [building with an AI assistant](#build-with-an-ai-assistant). |

## Your first scene

1. In the **Tileset** tab press **Start**. The tileset viewer appears in the viewport.
2. Press **Import to Slot A** and choose a tileset, for example `farm.png` from the folder `farm`.
3. Switch on **Edit**. Under **Tileset Settings** set *Columns* 10, *Rows* 8, *Cell Width* 32 and *Cell Height* 32.
4. Switch back to **Build**. Click a tile in the viewer, then click in the viewport. Hold the button to go on painting.
5. Press `Z` and choose *Material Preview* to see the textures.
6. `Esc` or **Stop** ends it.

!loop tilesnap-paint.mp4 | Drag open a whole field, or click tile by tile

Everything you build goes into one object, `TilesetMesh`. `Ctrl` `Z` works while you paint.

> All 20 tilesets have the same grid of 10 x 8. Save it once as a [preset](#presets), and the next one is ready with a click.

## The tileset viewer

- **Pick:** click a cell, or drag over several to place them as one block.
- **Move and resize:** drag the title bar, or a corner. If it is gone, switch on **Edit** and press **Reset Viewer Position**.
- **More tilesets:** set **Slots Count (A-E)** to have up to five open. Switch between them with the tabs above the viewer.
- **Uneven tilesets:** with **Edit** on, drag the edges of single cells.

### Your own tilesets

Any picture will do. Tell TileSnap how it is divided:

| Setting | What it means |
|---|---|
| Columns, Rows | How many cells there are across and down |
| Cell Width, Cell Height | The size of one cell in pixels |
| Offset X, Y | The margin before the first cell |
| Padding X, Y | The gap between two cells |
| Tile Scale | How large a tile is in your scene |

## Build

### Three ways to work

| Mode | What it does |
|---|---|
| Place | Adds tiles. |
| Replace / Paint | Puts another picture on faces that are there already, on your own meshes, too. **Fit to Plane** stretches the selection over the whole face. **3D Paint** repaints every face that looks the same way. |
| Delete | Takes tiles away. |

Faces that a modifier makes, such as the copies of a Mirror, can't be replaced or deleted. The status bar tells you so.

### Seven brushes

| Brush | How it works |
|---|---|
| Single | One tile for each click. Hold to go on. |
| Square, Circle | Drag open an area. |
| Fill | Fills the empty area round the cursor, up to 200 tiles at once. |
| Continue | Puts another row beside a whole row of tiles. |
| Eyedropper | Click a tile in the scene, and its cell is picked in the viewer. |
| Random | Mixes up to 10 cells. Choose a slot number, then pick a cell in the viewer. They may come from different tilesets. |

## Where a tile lands

A new tile lies on the ground grid, goes on from the edge under your cursor, stands on top of others or goes up as a wall. The preview shows it before you click.

| Switch | What it does |
|---|---|
| Lock Rotation | Tiles keep their direction. |
| Lock Horizontal (Floor) | Only floors. |
| Lock Vertical (Wall) | Only walls. |
| Target Only Geometry | Only on what is there already, not on the ground. |
| Prevent Overlap | No second tile in the same place. You find it under **Edit**, in the *Tileset Settings*. |

### Turn and tilt

| Keys | What turns |
|---|---|
| `Shift` `Alt` `Wheel` | The plane you paint on |
| `Ctrl` `Shift` `Wheel` | The picture on the tile |
| `Shift` `Wheel` | A tile on an edge, for roofs and slopes |

You can change these keys in the add-on's preferences under **TileSnap Shortcuts**. How far one step goes is set by *Angle Step* and *Tex Angle Step* in the *Tileset Settings*.

## Autotiling

Borders draw themselves: ponds, roads, carpets, plateaus.

1. In the viewer drag over a block of 3 x 3 cells: four corners, four borders, and the middle.
2. Switch on **Autotiling**.
3. Paint. Each tile takes the corner, border or middle that suits its neighbors.

!loop tilesnap-autotile.mp4 | The stones find their place round the water

In the 20 tilesets, the two blocks of 3 x 3 at the top left are made for it. Larger blocks work, too: their inner cells repeat.

## The 20 tilesets

Farm, shrine, pirate cove, desert, winter village, neon alley, crypt, graveyard, space station, castle, tavern, candy land and more. Each has a folder of its own.

!picture tilesnap-tilesets.jpg | All of them are 10 cells across and 8 down

| File | What it is for |
|---|---|
| `farm.png` | The tileset. Use this one, with cells of 32 pixels. |
| `farm@4x.png` | The same at four times the size, with cells of 128 pixels |
| `farm_labeled.png` | A map with the column and row of each cell |
| `farm.json` | The names of the cells, and which blocks are made for autotiling |
| `farm.tsx` | The tileset for the map editor Tiled |

Many have a picture that ends in `_emit.png`, too: windows, lanterns, lava. Connect it to *Emission Color* in the material, and they glow.

## Presets

**Save All Settings** keeps the grid, the cell edges and the slots for next time. Under **Tileset Presets** press **Save As…** to give them a name, and **Load** them in any project. **Reset Settings** brings back how it came.

## Into your game

1. Select `TilesetMesh`.
2. Use **File > Export > FBX** or **glTF 2.0**.
3. In Unity, Godot or Unreal set the texture filter to *Point* or *Nearest*. It keeps the pixels sharp.

Every tileset has one material, and tiles that touch share their corners.

## Build with an AI assistant

An extra you can do without. Claude, Cursor or another MCP client sees your tileset, builds on the grid and looks at its own work in renders.

1. In the **Tileset** tab, under **AI Bridge (MCP)**, press **Start**.
2. You need Python 3.10 or newer. Unpack `tilesnap_mcp-0.1.0.zip`, open a terminal in that folder and run `python -m pip install ./tilesnap_mcp`. On macOS and Linux it is `python3`.
3. Put this into your assistant's MCP settings. Instead of `PYTHON` write the full path to your Python, and on Windows double every backslash.

```
{
  "mcpServers": {
    "tilesnap": {
      "command": "PYTHON",
      "args": ["-m", "tilesnap_mcp"]
    }
  }
}
```

| Program | Where it goes |
|---|---|
| Claude Desktop | *Settings > Developer > Edit Config*, then start it again |
| Claude Code | `claude mcp add tilesnap -- PYTHON -m tilesnap_mcp` |
| Cursor | *Settings > MCP > Add new global MCP server* |
| LM Studio | *Program > Install > Edit mcp.json* |

Then ask for something: *Load the farm tileset from my Documents folder and build a small barn with a fenced field next to it.*

> The bridge is off until you start it. It listens on your own computer only and runs nothing but TileSnap's building commands. Every change can be undone.

## Updates

Once a day TileSnap looks whether there is a new version, and shows a line at the top of its panel if there is. It does so only when online access is allowed in Blender. **Check for Updates** in the preferences switches it off. Nothing is installed by itself: get the new zip where you bought it and install it over the old one. Your settings and presets stay.

## If something goes wrong

| What you see | Do this |
|---|---|
| No *Tileset* tab | Press `N` in the 3D Viewport, and look in the preferences whether TileSnap is switched on. |
| Gray tiles | Switch the viewport to *Material Preview*. |
| A tile shows a piece of its neighbor | Look at *Columns*, *Rows*, the cell size, *Offset* and *Padding*. |
| Clicks do nothing | **Build** must be on, a cell must be picked, and the locks must allow the place under the cursor. |
| The AI bridge does not start | Another program may use its port. Choose another one in the preferences. |

Still stuck? Write to us from the page where you bought it, with your Blender version and a picture of the screen.

## Licenses

TileSnap is GPL-3.0-or-later. You may use the 20 tilesets in personal and commercial work.
