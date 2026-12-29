title: BArray
line: Draw a line, and your objects follow it
needs: Blender 4.0 to 4.5
cover: barray

## Start here

Draw on your model, and BArray places your objects along the stroke. The array stays editable: spacing, size, order and shape can change at any time, until you turn it into a mesh.

!youtube THllmx4Dv7M | What BArray can do | 2:42

### Install

1. In Blender open **Edit > Preferences > Add-ons**. In the menu at the top right choose **Install from Disk…** and pick `BArray[1.0.1].zip`. Don't unpack it. It is the newer one of the two zips, and you need only this one.
2. See that **BArray** is switched on.
3. In the 3D Viewport select a mesh, press `N` and open the **B-Series** tab.

> The panel shows only while a mesh is selected. Without one the tab may be missing.

## Your first array

1. Have two objects in the scene: a model to draw on, and something small to repeat.
2. Select the model you want to draw on.
3. In **Create** press **+**, click the new line and choose the small object below it.
4. Press **Drag Draw** and draw over the model. Each stroke joins the same array.
5. Press `Esc` or the right mouse button when you are done.

!loop barray-drag.mp4 | Draw first, then set the spacing in **Edit**

You work from left to right: **Create** makes an array, **Edit** changes it, **Finalize** turns it into a mesh.

> Don't press `Ctrl` `Z` after drawing. It can crash Blender. To remove an array, press the **X** beside its name in **Edit**.

## Ways to draw

| Tool | How it works |
|---|---|
| Drag Draw | Hold the button and draw. |
| Linear Draw | Click from point to point. `Esc` or a right click finishes the line. |
| Wrapper | Draw a rough loop, and it becomes a clean ring round the surface. The button beside it switches to the *Advanced Wrapper*, which is slower but better on complex or low-poly models. |
| Circle | Press in the middle and drag outwards. |
| Curve | Shape a curve with Blender's own tools, then press **Apply Curve Shape**. |

!loop barray-circle.mp4 | Rings on a round surface

### In the air

Turn off **Draw only to Surfaces** to draw beside the model as well. *Curve* works only then. If you have a curve already, choose it under the drawing buttons and press **Apply Selected Curve**.

### Both sides at once

Turn on **Use Mirror** and choose X, Y or Z. BArray mirrors at the origin of the model you draw on. An array that is there already can be mirrored under **Edit > Mirror**. **Apply Mirrors as New Collections** makes both sides independent.

!loop barray-mirror.mp4 | On the surface, in the air, and mirrored

### Before you draw

| Setting | What it does |
|---|---|
| Forward Axis | The side of your object that points along the line. Change it if everything stands sideways. |
| Protect Scale | Keeps the size of your object. It is on at first. Turn it off to use *Scale*. |
| Include Modifiers | Copies the modifiers of the object, for example its Bevel. It stands under the object in the list. |
| Include Children | Copies what is parented to the object, for example the light in a lamp. |
| Line Corrector | Smooths a shaky hand. *Weight* says how much. |
| Prevent Overlap | Breaks the stroke where another array stands. |

## Edit an array

Select the model you drew on, open **Edit** and tick the array. The eye hides it, the **X** deletes it.

**Flip Horizontally** turns the direction of the line round, **Flip Vertically** turns the objects over.

### Spacing

| Mode | What it does |
|---|---|
| Default | The same distance from middle to middle. |
| Difference | The same gap between objects, whatever their size. At 0 they touch. |
| Equidistant | Spreads them evenly round a closed ring. |
| Incremental | The distance grows along the line. This one is still in development. |

### Turn, lift, grow

- **Distance Offset** lifts the objects off the surface or sinks them in.
- **Rotation Offset** turns each one where it stands.
- **Rotate to Target** makes all of them look at one object.
- **Set Separately by Object** or **by Column** gives each its own values.
- **Incremental Transforms** adds a little rotation or size with every step.
- **Columns** makes rows beside the line, and a grid out of one stroke.

!loop barray-columns.mp4 | Three columns, each with its own size

!loop barray-tune.mp4 | One grid: larger, steeper, more random

### Several objects

Put more than one object into the list, then choose under **Distribute** how they take turns:

| Mode | Example |
|---|---|
| Pattern | 2 cubes, 1 ball, 2 cubes, 1 ball … |
| Ratio | The first 75 % cubes, the rest cones |
| Random | By chance. An object with *Weight* 5 comes five times as often as one with 1. |

!loop barray-pattern.mp4 | The same ring in all three modes

### A bit of chance

**Randomize** varies spacing, distance, rotation and size. **Random Seed** gives another version, and the same number always gives the same one back. With **Advanced Randomization** you set the smallest and the largest value yourself. The values under *Transform* no longer count then.

## Fit it to the surface

All of this stands under **Edit > Deform**.

| Tool | Good for |
|---|---|
| Shrinkwrap | Closes the gap between object and surface. |
| Smart Deform | Bends plates, scales and panels along the surface. Start with *Subdivisions* at 1 or 2, and set the height with *Offset*. |
| Lattice Deform | Soft things that press against the surface, like cushions. |

*Smart Deform* and *Lattice Deform* can't be on together. If objects twist with *Smart Deform*, turn off **Align to Stroke Direction** under *Transform*.

!loop barray-bend.mp4 | Smart Deform, then Lattice Deform

### A pipe along the line

**Create Path Curve** lays a curve under your objects: a pipe, a rope, a cable. Its thickness is *Depth* under **Bevel**. The section can be round, another curve, or a profile you draw. If it has kinks, turn on **Line Corrector**.

!loop barray-path.mp4 | A curve that follows the array, with its own shape and color

## Finalize

The array can't be edited any more after most of these. Save a copy of your file first.

| Button | What you get |
|---|---|
| Parent to Target | The array follows the model. You can still edit it. |
| Cull Inside Faces | Deletes the faces hidden in the model. |
| Union, Subtract | Merges the objects with the model, or cuts their shape out of it. |
| Join Arrays | One mesh from all objects. |
| Join and Remesh | One closed mesh, for sculpting or 3D printing. It makes a copy unless you untick that. |
| Apply Lattice | Keeps the shape and removes the lattices. Needed before *Union*, *Subtract* and *Join*. |

!loop barray-cut.mp4 | From loose tiles to a cut in the model

### Physics

**Apply Physics Wrap** lets the objects fall until they rest on the model. For a chain or a string of beads turn on **Link for Physics Chain** first. `Esc` stops it. *Smart Deform* and *Lattice Deform* have to be off.

!loop barray-physics.mp4 | Rings that hold together as a chain

### Many arrays

Under **Global Actions** open **Merge / Duplicate**, tick the arrays and press **Merge Selected** or **Duplicate Selected**. **Clear All BArray Data** deletes every array of the selected model.

## If something goes wrong

| What you see | Do this |
|---|---|
| No *BArray* panel | Select a mesh, press `N` and open **B-Series**. |
| The drawing buttons are grey | Choose an object in the first line of the list. |
| *Edit* is empty | Select the model you drew on, not one of the copies. |
| Objects point the wrong way | Change **Forward Axis**. |
| *Scale* can't be changed | Turn off **Protect Scale**. |
| Bevel or other modifiers are missing | Turn on **Include Modifiers** for that object. |
| *Union* or *Subtract* fails | Close holes in both meshes first. Boolean needs closed shapes. |
| It gets slow | Lower *Subdivisions* or the resolution of the lattice, or use fewer objects. |

Still stuck? Write to us from the page where you bought it, with your Blender version and the text of the message.

## More help

The **?** at the bottom of the panel opens a PDF that goes through the settings one by one. The zip also holds 28 short films, in the folder `documentation`.

### Updates

BArray looks for a new version once a day when Blender starts. To stop that, open BArray in the add-on preferences and untick **Auto-check for updates on startup**.

### License

BArray is GPL-3.0-or-later. The license is in the zip.
