title: BRef
line: Your reference pictures, right in the 3D view
needs: Blender 4.3 to 5.0
cover: bref

## Start here

BRef lays pictures over the 3D view. Drag them where you need them, sort them into layers, and show only the ones you are working from.

!loop bref-move.mp4 | Drag it, pull a corner, done

### Which file

| File | What it is |
|---|---|
| `BRef+[2.0.1-Latest].zip` | BRef+, the newer one. This page is about it. Start here. |
| `BRef.zip` | BRef 1.6, the smaller, older one. [What is different](#bref-1-6) |

Install one of them, not both.

### Install

1. In Blender open **Edit > Preferences > Add-ons**. In the menu at the top right choose **Install from Disk…** and pick the zip. Don't unpack it.
2. See that **BRef+** is switched on.
3. In the 3D Viewport press `N` and open the **B-Series** tab.

## Your first pictures

1. In the **BRef+** panel press **+** and choose your pictures. Hold `Shift` or `Ctrl` in the file window to take several at once.
2. They appear at the bottom left of the view, up to four in a row.
3. Press **Interactive Mode**. Now you can move them.
4. Press `Esc` or the right mouse button to go back to your model.

!picture bref-add.jpg | A row of owls to look at while sculpting one

PNG and JPEG work best.

## Move and resize

All of this works in **Interactive Mode**:

| Do this | To |
|---|---|
| Drag the picture | Move it |
| Drag a corner | Resize it |
| Turn the mouse wheel over it | Make the selected picture larger or smaller |
| `Esc` or right click | Leave |

While it is on, you can still orbit the view and press buttons in the sidebar.

Once there is a picture, a small hand stands in the header of the 3D view. It starts *Interactive Mode* too, so you can close the sidebar.

### Exact values

Pick a picture in the list and open **Transform**: position, width and height, **Flip X** and **Flip Y**. Untick **Lock Aspect Ratio** to stretch it.

**Viewport Anchor** ties the picture to its place in the view. When the view changes its size, the picture moves and grows with it.

## Layers

Each picture has a layer from 0 to 99. It is the first number in the list, the second one is how see-through the picture is. New pictures go to the layer you are on.

- Turn off **Show All Layers** to see only one layer.
- The numbers in the header of the 3D view switch between layers. **All** shows everything.
- Where pictures overlap, the higher layer is on top.
- The eye hides a single picture.

!loop bref-layers.mp4 | One layer at a time, switched in the header

## Arrange many at once

Open **Auto Arrange**, choose how they should stand and press **Arrange All** or **Arrange Selected**.

| Setting | What it does |
|---|---|
| Horizontal, Vertical, Grid | A row, a column, or a grid with as many *Columns* as you like |
| Bottom Left, Center … | Where it begins |
| Gap, Edge | The space between the pictures, and to the edge of the view |
| Keep Current, Uniform, Fit to Viewport | Leave the sizes, make all the same, or make them fit |

## Front, side and top

For modeling after a drawing BRef can put pictures into the scene itself.

1. Open **Orthographic** and tick **Enable Orthographic References**.
2. Choose a picture for each side you have: Front, Back, Left, Right, Up, Down.
3. Press **Update Orthographic References**.

BRef turns and places them for you. *Distance* says how far they stand from the middle of the scene. In each box the first number is how see-through the picture is, the second its size. Press the update button again after a change. **Clear All References** removes them.

## Settings

- **Show Header Shortcuts:** the hand and the layer numbers in the header.
- **Mouse Wheel Resize** and *Resize Speed*.
- **Default Alpha:** how see-through new pictures are.
- **Frame Thickness** and **Handle Size** of the selected picture.
- **Snap to Grid:** pictures jump to a grid while you drag them. *Grid Size* is in pixels.

## Good to know

- Your pictures and their places are saved with the project file. The picture files stay where they are on your disk. If you move or rename them, BRef can't show them any more.
- The pictures over the view are for working. They don't show up in the render. The ones from *Orthographic* don't either.

## BRef 1.6

It does the basics: drag, resize, layers, flip, grid and the six views. What is different:

- It stands in its own tab, **BRef**.
- *Interactive Mode* is called **Enter Drag Mode**.
- To resize, drag the top right corner, or hold `K` and drag. The mouse wheel zooms the view as usual.
- There are no buttons in the header, no anchors and no eye for single pictures.

!picture bref-views.jpg | The older BRef at work, version 1.4

## If something goes wrong

| What you see | Do this |
|---|---|
| No *BRef+* panel | Press `N` in the 3D Viewport and open **B-Series**. BRef 1.6 is under **BRef**. |
| I can't drag a picture | Press **Interactive Mode** first. |
| *Exit Interactive* does nothing | Press `Esc` or the right mouse button in the 3D view. |
| A picture is in the list but not in the view | Look at its eye and its layer. If both are right, the file was moved: remove the picture and add it again. |
| The wheel zooms instead of resizing | Point at the picture that is selected. A click selects it. |

Still stuck? Write to us from the page where you bought it, with your Blender version and the text of the message.
