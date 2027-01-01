title: HairShaper Studio
line: Grow and groom hair in Blender, then make game cards or a solid mesh for printing
needs: Blender 4.2 or newer · Windows, Linux and macOS · See testing notes below
cover: hairshaper

## Start here

HairShaper Studio 0.1.0 grows strands on a character mesh. Try a style first to see how the hair fits. For a custom hairline, paint the roots and draw guides to set the direction of each lock.

!youtube JDXcEMtZXU4 | HairShaper Studio in Blender · Silent walkthrough by gizmoneko | 16:33

!chapters JDXcEMtZXU4 | 00:00 The card | 00:49 Styles | 01:54 Styles in parts | 02:51 Painting | 03:50 Guides | 04:37 Guide brushes | 05:53 Drawing hair by hand | 06:38 Partings, ties and buns | 07:34 Braids | 08:34 Curls on a guide | 09:16 Curl and clumps | 10:45 Color | 11:58 Beards, brows and lashes | 13:24 It follows the character | 13:39 Game cards | 14:41 Rig, export and Unreal | 15:32 Solid hair for 3D printing | 16:17 HairShaper Studio

## Install

Choose the ZIP for the computer running Blender. Leave it zipped. In **Edit → Preferences → Get Extensions**, open the arrow at the top right. Choose **Install from Disk** and select the file.

- Windows x64 — `hairshaper_studio-0.1.0-windows-x64.zip`
- Linux x64 — `hairshaper_studio-0.1.0-linux-x64.zip`
- Apple silicon — `hairshaper_studio-0.1.0-macos-arm64.zip`
- Intel Mac — `hairshaper_studio-0.1.0-macos-x64.zip` (untested)

> Blender 4.2–4.4 and the Intel Mac package are untested. The add-on was tried in Blender 4.5 LTS and 5.3. Export Groom and Send to Unreal need Blender 5.

### Open the card

Select the head or body mesh. In the 3D Viewport, press `N`, open **HairShaper** and choose **Open the card**. Drag the title to move the panel or drop it over the sidebar to dock it.

Click **+** and choose a layer. Pick its row to edit it. The eye hides the layer. Click the bin twice to remove it. Use `Ctrl Z` to undo a stroke or a layer change.

## Styles and parts

For a preset, start with an upright head facing Blender’s negative Y axis. Choose **Start from a style**, pick a thumbnail and check the hairline from the side as well as the front. There are 65 scalp styles, 17 beards and 9 mustaches.

!loop hairshaper-styles.mp4 | Trying different styles on the same head.

### Mix a style

Choose a front, top, sides and back separately. The library has 98 parts. Keep the sides you like and try different fronts. Check the joins with the head turned, then save the combination as a style or save a single part for reuse.

!loop hairshaper-parts.mp4 | Changing one section at a time.

## Paint the hairline

Pick **Paint → Where it grows** and brush over the skin. Start with the outline. Hold `Shift` to erase. Press `M` to switch Mirror off before painting an uneven hairline. Use `Z` and `X` to change the brush radius.

!loop hairshaper-paint.mp4 | Painting local length over the growth area.

- **Fullness** varies density within the painted area. Green is sparse, yellow uses the layer value and red is fuller.
- **Length** shortens or lengthens the hair locally. Try a shorter patch at the temples.
- **Keep clear** excludes roots from every layer on this mesh. Hold `Shift` to remove the exclusion.

Press `G` while painting or click **Grow** to see the result. For frequent changes, turn on live growth. Click **Done** to leave the tool.

## Guides and brushes

Use **Make guides in painted area** or draw your own guides. Pick **Guides** and grab a guide by its middle for a broad bend. Grab the tip to change the end. The root stays on the skin.

!loop hairshaper-guides.mp4 | Shaping a lock by moving its guides.

### Draw from scratch

You can draw directly on bare skin without painting a mask first. Draw the path from the root outward. Use **On the head** to follow the surface. Adjust the offset along the guide to lift the ends away from the scalp. Use **Seed** to place more guides.

!loop hairshaper-draw.mp4 | Drawing the path of the hair by hand.

### Comb and cut

Isolate a section with selection, hiding or locking. Use **Comb** to line up neighboring guides. Try **Lift** at the roots and **Gather** near the ends. Switch back to Grab and hold `Shift` to smooth a bend. For an even fringe, look straight at it and drag **Cut** across the guides at the desired height.

!loop hairshaper-cut.mp4 | Trimming several guides with one stroke.

## Partings and ties

On a scalp layer, choose **Part**. Draw the parting from the hairline back across the scalp. Check the direction on either side and comb the ends into place.

!loop hairshaper-part.mp4 | Drawing a parting across the scalp.

### Ponytails and buns

Gather the hair at the tie. Change the path of the tail with a curve, mirror the tie for pigtails or wind the hair into a bun. Check the silhouette from behind.

!loop hairshaper-tie.mp4 | Gathering long hair into a tied style.

## Braids

Select at least three guides for a loose braid. Try the three-strand, fishtail and rope patterns on the same selection to compare the shape of the weave.

!loop hairshaper-braid.mp4 | Braiding a selection of guides.

### Braids along the scalp

Use the **Braid** brush to draw the route on the head. For cornrows, draw adjacent paths and check their spacing from above.

!loop hairshaper-head_braids.mp4 | Following a path over the scalp.

## Curl and clumps

Select a guide and curl it. Read the graph from root on the left to tip on the right. Keep the left side low and raise the right to curl just the ends. Try a wave for a softer bend.

!loop hairshaper-curls.mp4 | Adjusting curl along a guide.

### Finish the layer

Open **Hair settings → Curl and clumps**. Adjust clumps to bring strands together, then add frizz to break up the outline. Inspect the ends up close. Under **More**, set strand thickness and use the root-to-tip graph to taper it.

!loop hairshaper-shape.mp4 | Changing the way the strands group together.

## Color

Switch to Material Preview to see color changes. In **Hair settings → Color**, set melanin, redness and gray or choose a dye. Edit the gradient from roots on the left to tips on the right.

Select guides before changing the color for a streak. Clear the selection to work on the whole layer again.

!loop hairshaper-colour.mp4 | Trying different hair colors.

## Facial hair

Use separate layers for a beard, stubble, eyebrows and fine fuzz. Paint the outline of a brow, then use **Flow** in the sidebar to turn the hairs. For eyelashes, trace the edge of the lid. Upper and lower lashes have separate layers.

!loop hairshaper-faces.mp4 | Trying beard styles on the face.

### Mustaches

Add a **Mustache** layer. Paint under the nose and check the upper lip from the side. Use **Ends** to turn the tips up or leave them straight.

!loop hairshaper-mustache.mp4 | Changing the shape of the mustache.

## Character movement

Pose the armature or change a shape key. Check the hairline, brows and eyelids while the skin moves. The hair follows the character’s skin. This attachment does not simulate swinging hair.

!loop hairshaper-moves.mp4 | Watching the roots follow the character.

## Game cards

Open **Export settings → Game cards**. Start with **Performance**, **Realistic** or **Cinematic**. Switch between the strand and card previews while you adjust width, lift, cutoff and shine. Check for gaps at the parting and along the silhouette.

!loop hairshaper-cards.mp4 | Making textured hair cards.

### Edit and export

In card editing, use `G` to move a card, `R` to turn it, `S` to change its width and `X` to delete it. Check the texture atlas and the scalp cap. Compare the four levels of detail at different viewing distances.

Use **Add rig** for bones or **Draw chains** to place them by hand. Export the cards as GLB or FBX for a game engine such as Unity, Godot or Unreal.

!loop hairshaper-rig.mp4 | Placing bones for the hair cards.

### Unreal strands

In Blender 5, choose **Export Groom** for an Alembic `.abc` groom. **Send to Unreal** transfers the character and strands with a material and binding.

## Solid hair for printing

Open **Export settings → Solid hair** and set the intended height in millimeters. Inspect the mesh from below as well as from the front. Use **Shell over the scalp**, or **With the head** for a combined piece.

!loop hairshaper-solid.mp4 | Rotating the solid hair mesh to check the shape of the locks.

For a hollow resin print, check the drain holes. Export STL or 3MF. Inspect the result in your slicer and check for open edges and disconnected pieces before printing.

## Troubleshooting

- **No new strands appear.** Select the correct layer, check its eye, inspect **Keep clear** and press **Grow**.
- **Only one lock changes color.** Clear the guide selection and edit the layer again. Use Material Preview to see the gradient.
- **Grooming slows down.** Reduce the viewport share under **More** and grow on demand while you edit.
- **A control is missing.** Close the floating card and check the HairShaper sidebar for **Flow**, **Volume**, **Spread** and the cards’ **Textures** folder.

## Credits

The demonstrations use [Generic Woman](https://sketchfab.com/3d-models/generic-woman-ff5571cf3b484f4385c305e0cd70ad21) and [Generic Man](https://sketchfab.com/3d-models/generic-man-9b4527d4bc524c31bed48054f0c04b71) by [Scanlab Photogrammetry Inc.](https://sketchfab.com/scanlabstudio), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The models were scaled, joined and cropped to busts for demonstration. They are not included in the add-on.
