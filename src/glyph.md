title: Glyph
line: Every sculpt brush on one wheel, right under your pen
needs: Blender 4.5 to 5.3 · Windows, macOS and Linux
cover: glyph

## Start here

Hold a key, pick, go on sculpting. The wheel opens where your pen is and holds whatever you put on it.

!loop glyph-pick.mp4 | Hold Space, click, let go: the brush is in your hand

### Install

1. In Blender open **Edit > Preferences > Get Extensions**. In the menu at the top right choose **Install from Disk…** and pick the zip. Don't unpack it.
2. Select a mesh, go to **Sculpt Mode** and hold `Space`. There it is.
3. All settings are in the sidebar: press `N` and open the **Glyph** tab.

!youtube IhO-aU512NE | All of it, step by step | 20:53
!chapters IhO-aU512NE | 0:44 Preferences | 7:15 Wheel settings | 11:07 Presets | 13:57 Your own brushes

## Use the wheel

1. Hold `Space`. The wheel opens where your pen is.
2. Click a brush. Its name stands in the middle.
3. Let go of `Space`, and the wheel is gone.

### Another key, another way

At the top of the **Glyph** tab:

- **Activation Hotkey:** another key instead of `Space`. It counts from that moment on.
- **Activation Mode:** *Hold & Release* is how it comes: the wheel stays as long as you hold the key. With *Toggle* one press opens it, and the next press or a click beside it closes it.

Even quicker: under **Preferences > Hover & Selection** switch on **Hover Select Brushes**. Then pointing is enough, without a click. **Close on Mouse Out** closes the wheel when you leave it.

## Size and strength

With the wheel open, press on its middle and drag.

!loop glyph-size.mp4 | Up and down is the size, left and right the strength

If you would rather have it the other way round, change it under **Preferences > Size & Strength Preview**. The speed of both can be set there, too.

## Remesh with a swipe

Press on the remesh icon and drag up or down. The grid shows how fine it will be, and how many points that makes. Let go, and it is done.

!loop glyph-remesh.mp4 | The number turns yellow above a million points, red above ten

- **Remesh Behavior** in the preferences: Glyph's gesture, or Blender's own box.
- **2D or 3D:** the grid in the middle of the screen, or on the model itself.
- **Min Limit** and **Max Limit** keep you from freezing Blender by accident.

## Put on it what you need

Open the wheel, keep `Space` down and click the small gear below the middle. Now it can be changed. For more than one or two changes set **Activation Mode** to *Toggle* first, then you need not hold the key.

!loop glyph-arrange.mp4 | Move, remove, add

- **Move:** click an icon, then click where it should go. The two change places.
- **Remove:** click the small cross on an icon.
- **Add:** click an empty place and choose from the list.

Click the gear again when you are done. To keep the wheel for next time, save it as a preset.

### More room

Under **Wheel Settings** choose one to four rings with **Stacks**, and 2 to 32 places for each with **Slices**.

!loop glyph-rings.mp4 | One ring or four

To put the brush you hold on a place, open its **Stack** in the same box and press the button beside that place.

## Make it yours

!loop glyph-looks.mp4 | The same wheel, dressed differently

- **Randomize!** under **Preferences** rolls a new look. The gear beside it holds back what should stay, such as your colors.
- **Colors, lines, icons** can all be set by hand, right below.
- **A picture behind it:** press **Add Background** under **Presets**, choose it in the list, and set how strong it is under **Preferences > Background Image**.

## Presets

A preset holds everything: brushes, rings, colors and the key.

1. Open **Presets** in the Glyph tab and press **Save New**.
2. To get it back, select it and press **Load**.
3. **Set Startup Preset** picks the one that is there whenever Blender opens.

**Import** and the arrow beside a preset bring presets in and out as files, for a second computer or a friend.

**Reset to Addon Default** puts the wheel back as it came. Your saved presets stay.

## Your own brushes

1. In Blender's preferences, under **File Paths > Asset Libraries**, add the folder with your brushes.
2. Pick one of your brushes in Sculpt Mode.
3. Under **Wheel Settings** open a **Stack** and press the button beside a place. It takes the brush you hold.

### With their own icons

Open **Custom Brushes** in the Glyph tab. **Find Automatically** looks for the pictures in your asset libraries. **Add Custom** takes single ones.

Glyph finds them by name, so a picture must be called like its brush. **Rename Auto** does that for you where it can.

!youtube __axa7m6DZw | Icons for your own brushes | 2:34

### Your own commands

Anything Blender can do fits on the wheel. Open **Custom Operators**, press **Add New Operator**, paste the Python command and give it an icon. From then on it is in the list for empty places.

## Colors for texture painting

In **Texture Paint** the same key opens a color menu.

!loop glyph-paint.mp4 | Pick a color, paint on

- The square is the color, the bar above it the hue, the bars on the left brightness and strength.
- The row on top keeps the last ten colors.
- Click an empty box on the right to keep a color there. **Save** stores the whole set under a name, **Manage** brings it back.
- Too small or too large? **Edit > Preferences > Add-ons > Glyph**.

## Update

Glyph looks for a new version by itself when Blender starts, once a day at most. If there is one, a red line at the top of the **Glyph** tab says so.

To look right away, open **Edit > Preferences > Add-ons > Glyph** and press **Check for Updates**. What is new stands there, too. If you would rather not have it look by itself, switch off **Auto Check Updates** in the same place.

Remove the old version, restart Blender, then install the new zip. Your settings and presets stay.

## If something goes wrong

### The wheel does not open

1. Are you in **Sculpt Mode**, with the mouse over the 3D view?
2. Is the key in the **Glyph** tab the one you press?
3. Does something else use that key? Search for it under **Edit > Preferences > Keymap**.
4. Restart Blender. Still nothing: switch the add-on off and on again.

### Words are missing or look like boxes

This happens after changing Blender's theme. Switch the add-on off and on again, or restart Blender. If only some words are gone, a color may be the reason: **Reset to Addon Default** shows it.

### An icon shows "not found"

Press **Refresh** under **Custom Brushes**. The picture's name must be the brush's name.

### The brush circle is gone

Open and close the wheel once. It puts the circle back every time it closes.

### "Pillow library not found"

Your Blender lacks a part that Glyph needs for pictures. Press **Try to Install Pillow** in the same window. It needs the internet once.

### Still stuck?

Come to the [Discord](https://discord.gg/3aKDV4vJkz) or write from the page where you bought it. Say which Blender version and system you use, and what you did just before.
