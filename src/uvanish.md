title: UVanish
line: Paint 3D models in Blender without UVs
needs: Blender 4.5 or newer · Windows, macOS or Linux · a mouse or a pen tablet
cover: uvanish

## Start here

You paint straight onto the model. There is nothing to unwrap before, and the export gives you a model with ordinary UVs and textures.

!film uvanish-tour.mp4 | The whole tour with voice, feature by feature

### Install

1. In Blender open **Edit > Preferences > Add-ons**. In the menu at the top right choose **Install from Disk…** and pick `uvanish-1.11.0.zip`. Don't unpack it.
2. Make sure that **UVanish** is switched on.

### Your first strokes

1. Select a mesh in *Object Mode*.
2. Press `N` in the 3D view, open the **UVanish** tab and choose **Start Painting**.
3. Paint with the left mouse button or a pen. The paint goes onto *Layer 1*. What the model looked like before stays untouched below it.
4. `Tab` leaves the paint mode. Save the .blend file: it keeps the paint and its layers.

!loop uvanish-start.mp4 | Open the tab, press the button, paint

> The full manual is part of the add-on: click the question mark in the panel. This page shows what each feature looks like.

## Mouse and keys

| Key | What it does |
|---|---|
| Left mouse button | Paint. With `Ctrl` the second color, with `Shift` a straight line from the last stroke |
| Right mouse button | Color wheel |
| `Space` | All brushes and blend modes |
| `F` | Size: move the mouse, then click |
| `Shift` `F` | Strength, for the spray its flow |
| `S` | Pick the color under the mouse |
| `X` | Swap the two colors |
| `E` `B` `G` | Eraser, blur, fill. The same key goes back to the brush |
| `P` `D` | Spray, sticker |
| `L` | Light on or off |
| `Ctrl` `Z` | Undo. With `Shift`: redo |
| `Ctrl` `D` | Drop the selection |
| `Ctrl` `I` | Turn the selection around |
| `Alt` click | Go on with another prepared mesh |
| `Alt` `H` | Hide or show the bar |

On a Mac, use `Cmd` instead of `Ctrl`.

!loop uvanish-keys.mp4 | Size, strength, color wheel, picker and eraser

## The bar

The bar at the bottom of the view has the tools, the two colors, the layer, the sliders, the channels, mirror and *Follow Surface*. With it you can close the side panel. Rest the mouse on a button to read what it does.

!loop uvanish-bar.mp4 | Everything within reach, and gone when you want the view for yourself

## Brushes

Press `Space` and click one. There are 48: pencils, inks, chalk, oil and watercolor, and brushes that print things, such as hair, fur, feathers, scales, stitches, chains and a zipper. Each one remembers what you change about it. The round arrow beside its name takes the changes back.

!loop uvanish-brushes.mp4 | One stroke of the hair brush is a whole lock

### Mixing colors

- **Strength** is how far one stroke goes, however often it crosses itself. Lower it and paint over another color to mix the two.
- **Flow** is how much each dab lays down. Below 1 the paint builds up while you move, like an airbrush.
- **Wet Edge**, under *Stroke*, lets the paint dry like watercolor: darker at the rim, thinner in the middle.

!loop uvanish-mix.mp4 | Half strength, low flow, wet edge

### On the surface or on the screen

With **Follow Surface** the brush lies on the model. A dab stays round on a slope and leaves out what lies behind an edge. Turn it off to paint flat on the screen, as Blender's own Texture Paint does.

!loop uvanish-surface.mp4 | Round dabs, also where the model turns away

### Make your own

**+** beside the name of the brush saves the brush in use. The arrow next to it imports the brushes of a Photoshop file (.abr). They stay on your shelf in every file.

!loop uvanish-own-brushes.mp4 | Change it, press plus, or load a file

## Pen tablet

The two pen buttons beside *Size* and *Strength* choose what the pressure changes, for each brush by itself. With both off, a brush ignores it.

**Tilt** changes the brush when you lean the pen: larger, weaker, softer or narrow. *From* and *To* set at which angle that begins and ends. If a brush gets wide although you hold the pen as always, raise *From*.

**Pen Test** shows in the view what your tablet sends. If nothing moves there, install the driver from the maker of the tablet, or choose the other entry under *Tablet* (Windows) and start Blender again.

!loop uvanish-pen.mp4 | Pressure first, then the side of the pencil

## Fine detail

Every face has its own small grid of paint samples. **Auto Detail** makes the grid finer where you paint, and only there. Come closer to paint an eye, and the eye gets sharp.

!loop uvanish-auto-detail.mp4 | More samples where the fine strokes are

- **Detail Level** sets how fine. More than 100% is for pictures from closer by.
- **Texture is full:** choose *Allow a Larger Texture*.
- **Large faces. Subdivide them:** use *Edge > Subdivide* in Edit Mode on them. The paint stays.

## The tools

### Fill

One click fills a part of the model. The list below the tools changes that to *Faces*, *Triangles*, an area of *Similar Color* or *Everything*.

!loop uvanish-fill.mp4 | Whole parts, single faces, or an area up to its outline

### Gradient

Drag from the first color to the second. With **All Sides** it also colors the back of the model.

!loop uvanish-gradient.mp4 | One drag, all around

### Spray

The paint comes for as long as you hold the button, also while the mouse stands still. Stay in one place and it gets denser. Pass quickly and only single drops land. *Drops* goes from a fine mist to large drops.

!loop uvanish-spray.mp4 | Dense, quick, and with big drops

### Straight lines and curves

`Shift` draws a straight line from the last stroke. The **Curve** tool wants three clicks: start, middle and end. **Editable Surface Path** makes stitches, seams and strands that you can bend later.

!loop uvanish-curves.mp4 | A bow through three points, and stitches along it

### Mirror

Every stroke appears on the other side, too, along the X, Y or Z axis of the model. It wants a model that is the same on both sides. On one that is a little crooked, a thin stroke can miss its other half in places.

!loop uvanish-mirror.mp4 | One side painted, both done

### Select

Pick an area with a box, a lasso, a polygon, by color or by part. `Shift` adds, `Ctrl` removes. The brush then stays inside, and the rest of the model is hatched.

!loop uvanish-select.mp4 | The brush stays inside

### Stickers

`D`, then click to place a picture. It stays editable on a layer of its own: `G` moves it, `Shift` `S` scales it, `Shift` `R` turns it.

!loop uvanish-stickers.mp4 | Move, turn, scale, place

### Smudge, blur and clone

**Smudge** drags the paint along like a finger, **Blur** softens it. For **Clone**, `Ctrl` click the place to copy from, then paint.

!loop uvanish-smudge.mp4 | Three ways to work with paint that is already there

## More than color

A stroke can paint color, roughness, metal and height at once. Turn them on under *Channels* or in the bar.

!loop uvanish-channels.mp4 | One line of gold: shiny, metallic and raised

**Smart materials** do that for the whole surface: porcelain, copper, leather, steel and others.

!loop uvanish-smart-materials.mp4 | The same model in four materials

## Layers

Your paint sits on layers. A new one goes right above the one you are on. Click one to paint on it, drag it to another place, hide it with the eye, or make it weaker. There are 15 blend modes: *Multiply* for shadows, *Screen* or *Glow* for light, *Color* to tint.

!loop uvanish-layers.mp4 | A picture made of layers

!loop uvanish-blend-modes.mp4 | The same layer in different modes

- **Clip to Layer Below** keeps a layer inside the paint of the one below.
- **Alpha Lock** keeps your strokes on what is already painted.

!loop uvanish-clip.mp4 | Clipped to the waves

### Masks

Choose **Mask** beside *Layer*. Painting shows the layer, `Ctrl` hides it. **From Region** turns your selection into the mask.

!loop uvanish-masks.mp4 | Hidden with Ctrl, and back again

### Edge wear, chips, dirt and rust

These fill layers know the shape of the model. *Edge Wear* and *Chipped Paint* find the edges, *Dirt* and *Rust* go into the hollows. Change the amount or the color whenever you like.

!loop uvanish-wear.mp4 | Years of use, on a layer

### Adjust Colors

Changes hue, saturation, brightness and contrast of everything below it. Nothing is painted over.

!loop uvanish-adjust.mp4 | One layer, all the colors

## Edit in 2D

For what is easier on a flat picture, such as text, a filter or a retouch.

1. Turn the view to the side you want and choose **Edit in 2D**. You get a picture of just this view, without light. It opens in the program you have chosen under *Program*.
2. Paint, and save the picture under its own name, as a PNG or a PSD. From Krita, Clip Studio Paint or GIMP, export a PNG over the old one.
3. Choose **Bring Back**. Only what you have changed lands on the model, on a layer of its own.

!loop uvanish-edit-in-2d.mp4 | To Krita and back

> Keep the size of the picture and the shape and pose of the model. Otherwise the changes don't fit.

## Any model

### With textures already

The paint starts with the color, roughness and metal of the materials on the model, and you go on from there. The normal map, glow and transparency stay as they are, and the export writes them out again.

!loop uvanish-textured.mp4 | New stripes on top of the old textures

### Sculpts, scans and generated models

You can paint on a mess of triangles as it is. If a model is very dense or broken, choose **Create Paint Target** first: you get a clean, solid copy to paint on. Export it with *High-Poly Normals*, and the fine relief of the original comes back as a normal map.

!loop uvanish-any-mesh.mp4 | Nobody has to unwrap these

### Change the mesh later

The paint follows cuts, bevels, extrusions and other edits.

!loop uvanish-mesh-edit.mp4 | A longer neck, the same paint

## Export

Leave the paint mode, select what you want to export and choose **Export Model + Texture**. The settings are on the right side of the file window. Press `N` there if you don't see them.

| Target | What you get |
|---|---|
| Unreal Engine | FBX with a DirectX normal map. Turn off *Recompute Normals* at the import, and *sRGB* on the ORM map |
| Unity URP, HDRP | FBX and a mask map for the Lit shader. Turn off *sRGB* on the mask map |
| Godot | One GLB file with everything inside. Turn on *High Quality* for its textures in Godot |
| Custom | FBX, GLB, glTF or OBJ, and your choice of normals |

!loop uvanish-export.mp4 | From the panel to the engine

- **Fewer Islands** cuts the model into a few large pieces, so that you find your way on the texture in other programs.
- **Keep Last UVs** uses the layout of your last export again. Paint a second color version and just swap the textures.
- To use a UV map of your own, pick it under *UV*. Its islands must not overlap.

## If something goes wrong

- **The brush leaves no paint:** read the line under the title of the panel. You may be on a mask, or on the base below a layer that covers it. Look at the selection as well.
- **A message mentions the normals:** in Edit Mode use *Mesh > Normals > Recalculate Outside*.
- **Lines look blocky or fuzzy:** see [Fine detail](#fine-detail).
- **The model is gray:** this view shows no textures. Go to *Material Preview*.
- **The model shows in Solid but not in Material Preview:** give Blender a minute the first time. If it is still missing, update the driver of your graphics card, or choose *OpenGL* under *Edit > Preferences > System > Backend*.
- **Shiny or dark patches in the engine:** turn off *sRGB* for the ORM or mask map.
- **Colored steps along the paint in Godot:** select the color texture, open the *Import* tab, turn on *High Quality* and click *Reimport*.
- **Thin leaves disappear in the export:** choose a larger *Size*.

## Good to know

- You paint on one mesh at a time. `Alt` click changes to the next.
- A larger paint texture needs more graphics memory. If painting becomes slow, use a smaller one.
- Glow and Model Opacity show in Material Preview, not in Solid shading.
- Once a day UVanish asks its public page on GitHub for the number of the latest version, if Blender may go online. It sends nothing about you or your work. You can switch that off in its preferences.
