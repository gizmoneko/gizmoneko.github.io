title: CelTrace
line: Video to Grease Pencil drawings you can edit
needs: Blender 4.5 or newer · Tested on Windows
cover: celtrace

## Start here

CelTrace takes pictures from your video and traces each one into a Grease Pencil keyframe. After that they are ordinary strokes: move them, redraw them, give them another color. Everything runs on your computer.

!film celtrace-film.mp4 | From the video to the edited animation, in a minute and a half

### Install

1. Is **Video to Grease Pencil** or an older CelTrace installed? Switch it off first. They use the same commands.
2. In Blender open **Edit > Preferences > Add-ons**. In the menu at the top right choose **Install from Disk…** and pick `celtrace-1.0.0.zip`. Don't unpack it.
3. See that **CelTrace** is switched on.

`CelTrace-Examples-1.0.0.zip` holds four videos, four Blender scenes and the film above. Unpack it into a folder of its own and keep the files together. The scenes were saved in Blender 5.3. In an older Blender import the videos instead.

## Your first clip

1. Start a new scene at 24 fps and stay in *Object Mode*.
2. In the 3D Viewport press `N` and open the **CelTrace** tab.
3. Press **Choose Video** and pick `Hop.mp4` from the examples.
4. Choose **Entire Video** and 2 under *Sample every*. Leave *Merge Repeats* on Auto and *Timeline Start* on 1.
5. Under **Drawing Style** choose **Ink**, and *Lines Only* for the colors.
6. Press **Preview First Frame** to see how it will look. Delete that drawing before you go on.
7. Press **Import as Animation** and play it.

!loop celtrace-trace.mp4 | 24 drawings for two seconds, each with its key

**Show Drawing** selects the result and brings it into view.

## Timing

### How often to draw

| Sample every | In 10 seconds at 24 fps |
|---|---|
| 1 frame | up to 240 drawings |
| 2 frames | up to 120 drawings |
| 3 frames | up to 80 drawings |
| More | any step up to 120 frames |

The clip always stays as long as it was. Each drawing is only held longer.

!loop celtrace-timing.mp4 | On twos: half the drawings, the same two seconds

> Set your scene to the frame rate of the video before you import. Otherwise some drawings can fall on the same frame, and only the first of them stays.

### Only a part

Choose **Custom** and set *From* and *To*. Frames count from 1, and both ends are included. *To* at 0 means the end of the clip. *Timeline Start* is where the first drawing goes in your scene.

An example: frames 11 to 20, every third, at *Timeline Start* 50 give keys at 50, 53, 56 and 59.

### Pictures that repeat

| Merge Repeats | What it does |
|---|---|
| Auto | Holds a drawing while the picture stays the same. Overlooks the slight noise of compression on a white ground. |
| Exact Only | Holds only what is exactly the same. |
| Off | A drawing of its own for every sample. |

### Afterwards

Select the drawing and open the **Dope Sheet**, set to *Grease Pencil*.

- Move a key with `G`, delete it with `X`.
- To hold a drawing longer, move the next key later.
- To change just one frame of a held drawing, duplicate its key first.

The last drawing stays until another key follows.

## Edit the drawings

1. Select the drawing, go to *Edit Mode* and keep the overlays on.
2. Select strokes. Move them with `G`, make them larger or smaller with `S`.
3. For a new color give them another material.

!loop celtrace-edit.mp4 | The butterfly grows, comes closer and turns red

What you do changes the drawing you are on. To change several at once, turn on *multiframe editing*. If you traced colors, **Lines** and **Fills** are two layers. Unlock *Fills* to work on it.

## The look

| Drawing Style | Good for |
|---|---|
| Auto | Decides for each picture. |
| Ink | Clean line art. |
| Outlines | Shaded pictures: it draws the edges. |

| Colors | What you get |
|---|---|
| Automatic | Lines and flat colors, as far as they are there |
| Lines Only | Only the lines |
| Fills Only | Only the color shapes |
| Flat Colors | Dark lines and flat paint, apart from each other |
| Flat Colors Plus | The same, with the paint closed under the lines. Try it for dark outlines over flat color. |

**Draft** is for a quick test, **Balanced** for less detail, **High Detail** for the finest lines. It is the slowest. **Line Thickness** makes all lines thinner or thicker.

### More settings

- **Advanced Settings:** layers, materials, detection, speed. What you like can be saved under *My Presets*.
- **Scene Options:** see the drawings while they are made, fit them to the camera, bring the sound along, or put the video behind the drawing.

## Other ways in

- **Drop it:** drag a video from a folder into the 3D Viewport and choose **Lines Only**, **Fills Only** or **Lines & Fills**.
- **Lines and colors in two videos:** drop both together. Size, frame rate and length must be the same. If they are the wrong way round, swap them in the window.
- **Pictures and sequences:** **File > Import > CelTrace · Grease Pencil**. *Frames per Image* says how long each one stays.
- **From the Video Editor:** select a strip, press `N` and open **CelTrace**. Your edit stays as it is. Strips with effects or another speed don't work.

## What works best

Clean, dark lines on a light ground, or flat colors. Photographs, soft gradients, motion blur and strong compression need cleaning up afterwards.

CelTrace traces the pictures that are there. It does not choose key poses, does not draw what lies in between, and does not guess colors for a black and white clip.

Is your shot long? Try a few seconds of it first, with **Custom** and **Draft**.

!loop celtrace-scenes.mp4 | The four example scenes. Their colors were added after tracing

## If something goes wrong

| What you see | Do this |
|---|---|
| No *CelTrace* tab | Press `N` in the 3D Viewport, and look in the preferences whether CelTrace is switched on. |
| Its buttons behave oddly | Switch off *Video to Grease Pencil* and older versions of CelTrace, then start Blender again. |
| Two drawings on top of each other | The preview is still there. Delete or hide it. |
| Fewer drawings than expected | *Merge Repeats* holds what stays the same. Set it to *Off* for a key each time. |
| Specks in the background | Raise *Threshold* under **Advanced Settings > Detection**. With *Outlines* it is *Contrast*. |
| It takes very long | Use *Draft*, a larger step or a shorter part. |

Still stuck? Write to us from the page where you bought it, with your Blender version and the text of the message.

## Licenses

CelTrace is GPL-3.0-or-later. It is a changed edition of Video to Grease Pencil. The Python source and the license are in the zip.
