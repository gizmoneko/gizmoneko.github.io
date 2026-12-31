title: UVanish
line: Paint 3D models in Blender without UVs
needs: Blender 4.5 or newer · Windows or macOS, Linux untested · a mouse or a pen tablet
cover: uvanish

## Start here

You paint straight onto the model. There is nothing to unwrap before, and the export gives you a model with ordinary UVs and textures.

!film uvanish-tour.mp4 | The whole tour with voice, feature by feature

### Install

1. In Blender open **Edit > Preferences > Get Extensions**. In the menu at the top right choose **Install from Disk…** and pick `uvanish-1.11.0.zip`. Don't unpack it. If Safari does that by itself, turn off *Open safe files after downloading* in its settings and download it again.
2. Move the mouse over the 3D view and press `N`. UVanish has its own tab there.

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
| `F` | Size: move the mouse, then click. `[` and `]` also change it |
| `Shift` `F` | Strength, for the spray its flow |
| `S` | Pick the color under the mouse |
| `X` | Swap the two colors |
| `E` `B` `G` | Eraser, blur, fill. The same key goes back to the brush |
| `P` `D` | Spray, sticker |
| `L` | Light on or off |
| `Ctrl` `Z` | Undo. With `Shift`: redo |
| `Ctrl` `D` | Drop the selection |
| `Ctrl` `I` | Turn the selection around |
| `Alt` click, `Alt` `Q` | Go on with another prepared mesh |
| `Alt` `H` | Hide or show the bar |

On a Mac, use `Cmd` instead of `Ctrl`.

!loop uvanish-keys.mp4 | Size, strength, color wheel, picker and eraser

## What you see

*Solid* shading shows the paint in a soft light and is the fastest place to paint. `L` takes the light away and shows the bare colors. Go to *Material Preview* to see roughness, metal, height, glow and transparency.

You can paint in every 3D view: front and side next to each other, in Quad View, or with one view over the whole window. The bar goes with the mouse.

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
- The **Detail** tool makes the faces that you paint over finer by hand.
- To make the whole model finer, choose a larger size under *Resolution* and click **Re-layout**. The paint stays.
- **Texture is full:** choose *Allow a Larger Texture*.
- **Large faces. Subdivide them:** use *Edge > Subdivide* in Edit Mode on them. The paint stays.

## The tools

### Fill

One click fills a part of the model. The list below the tools changes that to *Faces*, *Triangles*, an area of *Similar Color* or *Everything*.

!loop uvanish-fill.mp4 | Whole parts, single faces, or an area up to its outline

**Fill Selected Faces** at the top of the panel colors what you have selected in *Edit Mode*. With vertices or edges selected, the color fades towards the next ones, and *Softness* sets how far.

!loop uvanish-fill-selected.mp4 | Select in Edit Mode, fill in one click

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

### Glow and see-through parts

**Glow** makes the color of a layer emit light. **Model Opacity** lets a layer fade the model or cut holes into it. You see both in *Material Preview* and in renders as soon as you leave the paint mode. The export writes a map for each.

!loop uvanish-glow.mp4 | The paint on this layer is a light

### Adjust Colors

Changes hue, saturation, brightness and contrast of everything below it. Nothing is painted over.

!loop uvanish-adjust.mp4 | One layer, all the colors

## Fill and bake

**Fill**, **Fill with Image** and **Fill with Material** cover the whole surface, the selected faces, the edges, the hollows or what faces up. They go onto the layer or mask that you are on. An image is laid on from three sides, so it needs no UVs either.

**Bake Occlusion** stores soft contact shadows for the export and for the masks. **Bake Height from Mesh** takes the relief of a sculpted copy.

## Edit in 2D

For what is easier on a flat picture, such as text, a filter or a retouch.

1. Turn the view to the side you want and choose **Edit in 2D**. You get a picture of just this view, without light. It opens in the program you have chosen under *Program*.
2. Paint, and save the picture under its own name, as a PNG or a PSD. From Krita, Clip Studio Paint or GIMP, export a PNG over the old one.
3. Choose **Bring Back**. Only what you have changed lands on the model, on a layer of its own.

!loop uvanish-edit-in-2d.mp4 | To Krita and back

One picture shows one side. Take one from the front and one from the side. The pictures lie in the folder *UVanish 2D* beside your .blend file, and you can delete them when you are done.

> Keep the size of the picture and the shape and pose of the model. Otherwise the changes don't fit.

## Any model

### With textures already

The paint starts with the color, roughness and metal of the materials on the model, and you go on from there. The normal map, glow and transparency stay as they are, and the export writes them out again.

!loop uvanish-textured.mp4 | New stripes on top of the old textures

### Sculpts, scans and generated models

You can paint on a mess of triangles as it is. If a model is very dense or broken, choose **Create Paint Target** first: you get a clean, solid copy to paint on. Leave the original in its place and export the copy with *High-Poly Normals*: the fine relief of the original comes back as a normal map.

!loop uvanish-clean-copy.mp4 | A clean copy with the colors of the original

!loop uvanish-any-mesh.mp4 | Nobody has to unwrap these

### Change the mesh later

The paint follows cuts, bevels, extrusions and other edits.

!loop uvanish-mesh-edit.mp4 | A longer neck, the same paint

## Saving

- The paint is stored in the .blend file. Save it as usual, also while you paint.
- Paint stays with its object when you rename, copy or append it.
- Somebody without UVanish can open and render the file. It is only needed to go on painting.
- If only an exported GLB is left, import it and click **Start Painting**. Color, roughness and metal come back, the layers don't.

## Export

Leave the paint mode, select what you want to export and choose **Export Model + Texture**. The settings are on the right side of the file window. Press `N` there if you don't see them.

| Target | What you get |
|---|---|
| Unreal Engine | FBX with a DirectX normal map. Turn off *Recompute Normals* at the import, and *sRGB* on the ORM map |
| Unity URP, HDRP | FBX and a mask map for the Lit shader. Turn off *sRGB* on the mask map |
| Godot | One GLB file with everything inside. Turn on *High Quality* for its textures in Godot |
| Custom | FBX, GLB, glTF or OBJ, and your choice of normals |

!loop uvanish-export.mp4 | From the panel to the engine

- **Size** on *AUTO* picks a texture size for your paint, up to 4096. You can choose up to 8192.
- Several objects share one set of textures, or get one each with **Per Object**.
- **Separate Maps** also writes occlusion, roughness and metal as single gray images.
- **Fewer Islands** cuts the model into a few large pieces, so that you find your way on the texture in other programs.
- **Keep Last UVs** uses the layout of your last export again. Paint a second color version and just swap the textures.
- To use a UV map of your own, pick it under *UV*. Its islands must not overlap.
- Rigs, shape keys and animation come along in FBX and GLB. Modifiers that you see in the view become part of the model. A model with shape keys leaves them out.

## If something goes wrong

- **The brush leaves no paint:** read the line under the title of the panel. You may be on a mask, or on the base below a layer that covers it. Look at the selection as well.
- **A message mentions the normals:** in Edit Mode use *Mesh > Normals > Recalculate Outside*.
- **Lines look blocky or fuzzy:** see [Fine detail](#fine-detail).
- **The model is gray:** this view shows no textures. Go to *Material Preview*.
- **The model shows in Solid but not in Material Preview:** give Blender a minute the first time. If it is still missing, update the driver of your graphics card, or choose *OpenGL* under *Edit > Preferences > System > Backend*.
- **Shiny or dark patches in the engine:** turn off *sRGB* for the ORM or mask map.
- **Colored steps along the paint in Godot:** select the color texture, open the *Import* tab, turn on *High Quality* and click *Reimport*.
- **Thin leaves disappear in the export:** choose a larger *Size*, or give small parts textures of their own with *Per Object*.
- **Paint sits in a strange place after subdividing:** set *UV Smooth* of the Subdivision modifier to *None*.
- **An error message:** the whole text is in Blender's *Info* editor.

## Good to know

- You paint on one mesh at a time. `Alt` click changes to the next.
- A larger paint texture needs more graphics memory. If painting becomes slow, use a smaller one.
- Faces with more than four corners become triangles when you start. Your original mesh is kept.
- UVanish needs one free UV slot on the mesh. Blender allows eight.
- Above about 200,000 faces, fine textures of the original model may get softer. UVanish tells you.
- Once a day UVanish asks its public page on GitHub for the number of the latest version, if Blender may go online. It sends nothing about you or your work. You can switch that off in its preferences.
