title: BMixer+
line: Materials in layers, painted onto your model
needs: Blender 4.3 to 5.0 · Cycles and Eevee
cover: bmixer

## Start here

BMixer stacks materials on top of each other. Each layer wraps around the model by itself, and a mask or your brush decides where it shows.

!loop bmixer-mix.mp4 | One material over another

### Install

1. In Blender open **Edit > Preferences > Add-ons**. In the menu at the top right choose **Install from Disk…** and pick the zip. Don't unpack it.
2. In the 3D Viewport press `N` and open the **B-Series** tab.

!youtube 7vSr9Vts-RY | The full tutorial | 1:23:30

Every chapter below has a button that opens this film at the right moment.

## Set up the library

!watch 7vSr9Vts-RY 0:37

A library is an ordinary folder on your disk with one folder in it for each material. Keep it where you like.

1. Open the **PBR Library** box at the bottom of the panel.
2. Press `+` and choose the folder that holds your material folders.
3. Press the round arrow whenever you added materials.

Your own materials work, too, if the pictures are named the usual way:

| Channel | One of these words in the file name |
|---|---|
| Base color | color, albedo, diffuse, basecolor |
| Normal | normal, nrm, normalgl |
| Roughness | roughness, rough |
| Metal | metallic, metalness, metal |
| Height | displacement, disp, height |
| Occlusion | ao, occlusion |
| Glow | emission, emissive |
| Transparency | alpha, opacity, mask |

## Your first material

1. Select your object and press **Create BMixer Material**.
2. Say whether the mesh has good UVs. With **No**, BMixer makes some and wraps the textures around the model by itself.
3. Pick a material in the library. It goes to the layer that is active.
4. Press `+` in **Texture Layers** for the next one.

!youtube iZi5c0x7ZJo | An axe from grey to finished | 4:33

## The buttons on top

!watch 7vSr9Vts-RY 2:57

| Button | What it does |
|---|---|
| **Sync Real Time** | Every change shows at once. On a heavy material switch it off and press **Apply Changes** when you are ready. |
| **Rebuild Material** | Builds all nodes anew. Try this first if something looks odd. |
| **Clean Orphaned Nodes** | Removes nodes that nothing uses. |

## Real height

!watch 7vSr9Vts-RY 5:09

Under **Global Settings > Displacement Settings** the height maps push the surface out.

- **Scale:** 0.10 to 0.35 is a good start.
- **Enable Subdivision** gives the mesh the points it needs. *Modifier* can be undone. *Mesh* changes the model for good.

## Layers

!watch 7vSr9Vts-RY 6:16

The list works like in a picture editor: the layer above covers the one below. Add, remove, copy and move them with the buttons beside the list. The eye hides a layer.

### Texture maps

!watch 7vSr9Vts-RY 6:54

- **Triplanar or UV.** Triplanar wraps the texture around without a UV map. UV uses your own.
- **Auto-Assign PBRs** fills all channels from one folder.
- **Strength** sets how strongly each channel counts.
- **Use Plain Color** replaces the picture with a color or a gradient.
- **Use Tint** colors the whole texture. **Use Layered Tint** changes one color in it into another, as often as you like.
- **Has Emission** makes it glow, everywhere or only where a certain color is.
- **Make Glassy** turns the layer into glass.

### Finer settings

!watch 7vSr9Vts-RY 13:14

**Detailed Parameters** holds what a layer can do beyond that: light under the skin, sheen for cloth, a clear coat, glass, and fixed values for color, roughness and metal.

## Paint a layer on

!watch 7vSr9Vts-RY 20:32

From the second layer on there is a **Brush Mode**. The layer shows only where you paint.

!loop bmixer-paint.mp4 | The material goes where the brush goes

1. Open **Brush Mode** and tick **Enable Brush Mode**.
2. Choose a resolution and press **Start Painting**.
3. Press **Stop Painting** when you are done. The cross beside it clears the layer.

## Let a mask decide

!watch 7vSr9Vts-RY 32:49

**Layer Mask** spreads a layer by a pattern instead of by hand: noise, cells, lines, or only the edges of the model. *Threshold* sets how much is covered, *Smoothness* how soft the border is, *Seed* rolls the dice again.

### Only from above, only from one side

!watch 7vSr9Vts-RY 53:19

**Axis Mask** limits a layer to one direction: snow on top, mud below, dust on one side.

### Only over certain layers

!watch 7vSr9Vts-RY 50:17

**Selective Blending** lets a layer lie over the layers you name and leave the others alone. It appears from the third layer on.

## Place and blend

!watch 7vSr9Vts-RY 23:13

**Transform** moves, turns and scales the texture of one layer. **Face Blending** sets how the sides melt into each other:

- round models: a power of about 1 to 3
- models with flat sides: over 100

!watch 7vSr9Vts-RY 23:56

## No repeating pattern

!watch 7vSr9Vts-RY 58:23

**Anti-Tiling** has two switches. **Voronoi Rotation** turns the tiles at random. **Color Variation** makes some spots darker than others. Use both on large surfaces.

## Decals

!watch 7vSr9Vts-RY 1:11:22

Stickers, letters and scratches as a picture on the surface. Press `+` in **Decals** and choose a picture. You move it like any other object.

- **Flip** and **Mirror** in three directions
- **Tint** and **Keyed Emission** for color and glow
- **Edge Wear** rubs the border off
- **Fix Aspect Ratio** if the picture looks squashed

## Bake it

!watch 7vSr9Vts-RY 1:00:51

**Intelligent Bake** turns all layers into one set of textures, for a game engine or another program.

1. Choose the maps you need and their resolution.
2. Leave *Displacement and Bump* on the recommended setting.
3. Set the **Export Path** and the format.
4. Tick the copy under **After Baking**, and you get your object once more with one simple material.
5. Press **Bake BMixer Material**.

Baking takes a while, and Blender does not answer meanwhile. That is normal. Save your file before.

Decals can go in, too: tick **Bake Decals**.

!watch 7vSr9Vts-RY 1:19:22

## Watch it on real models

!youtube zQpZDsEliXw | Texturing a whole car | 31:39
!youtube RxM2FyrEJhU | Texturing an anime girl | 17:23
!youtube JnLSaHyK-Vo | Texturing WALL-E, a timelapse | 6:48

## If something goes wrong

| You see | Do this |
|---|---|
| Something looks odd after many changes | **Rebuild Material** |
| Changes do not show | Is **Sync Real Time** off? Then press **Apply Changes**. |
| Blender got slow | Switch **Sync Real Time** off, lower the subdivision, hide layers you don't need. |
| The library is empty | Press the round arrow. The folder you chose must hold *folders* of materials, not the pictures themselves. |
| The texture is stretched | Set the layer to **Triplanar**, or unwrap the model again. |
| Baked textures have dark spots | Tick **Use Smart UV Project for Baking**, and use more samples. |

Still stuck? Write to us from the page where you bought it. Say which Blender version you use and what you did just before.
