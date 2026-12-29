title: Anime Hair Studio
line: From a portrait to 3D anime hair you can shape
needs: Blender 5.0 to 5.3 · Windows 10/11 or Linux with an NVIDIA RTX 30 series or newer, 8 GB · Mac with Apple Silicon, 16 GB
cover: anime-hair-studio

## Start here

Give it a picture of a character, and it makes the hair in 3D and fits it to your head. The locks stay separate, so you can shape, shade and rig them. Everything runs on your computer. There is no account and no fee per picture.

!film anime-tour.mp4 | From the portrait to the rig, in about a minute

### Which zip

You need **one**, about 4.7 GB. Don't unpack it.

| Your computer | The file |
|---|---|
| Windows 10 or 11 | `AnimeHairStudio-0.2.1-windows-x64.zip` |
| Linux | `AnimeHairStudio-0.2.1-linux-x64.zip` |
| Mac with Apple Silicon | `AnimeHairStudio-0.2.1-macos-arm64.zip` |

`AnimeHairStudio-Examples.zip` has 28 styles to practice with. Unpack this one.

### Install

1. In Blender open **Edit > Preferences > Add-ons**. In the menu at the top right choose **Install from Disk…** and pick your zip. Blender needs a while to unpack it.
2. Switch on **Anime Hair Studio**. Blender lists it with K3D Studios as its maker.
3. In the 3D Viewport press `N`, open the **Hair** tab and press **Open Hair Studio**. The first time a card for the setup appears. Leave the field for an existing project empty.
4. Read both licenses on the card. If you agree, tick both boxes and *Allow online access in Blender*, then press **Install local AI**.
5. Keep Blender open. The card shows the step it is at. When it is done, the **Create** tab opens.

The setup downloads another 7 to 9 GB on Windows and Linux, 3.5 to 4.5 GB on a Mac. Have 40 GB free. After that, the hair is made without the internet.

> For another drive set *AI runtime folder* in the add-on's preferences **before** you install. Take a short path, such as `D:\HairAI`.

!youtube Y6OCp_L0qcw | The whole way, step by step. Made with the first version: install as it is written here | 3:35

## Your first hairstyle

### 1. Pick the head

Work with a copy of your character, without hair.

| What you have | What to do |
|---|---|
| A VRM avatar | Press **Import VRM** and select its face. |
| A separate head | Select it in *Object Mode* and press **Use Mesh**. |
| Head and body in one piece | Press **Pick Vertices**, turn on X-Ray with `Alt` `Z`, select the whole head from chin to crown, the back, too, and press **Use Vertices**. |

!loop anime-head.mp4 | Head and body in one: only mark the head

Any head can be fitted. To export a VRM you need a VRM avatar.

### 2. Choose the picture

Under **Create > Single photo** take a portrait of one character with the whole hairstyle in it. A plain background and a view from the front or slightly from the side work best.

### 3. Generate

1. Set *Variations* to 1 for the start. Up to four are possible.
2. Press **Generate & Fit**. The first time takes longer, because the models are loaded.
3. Look at the back and the sides. Another *Seed* gives another reading of the same picture.

Choose the result you like before you shape it: switching to another one clears the changes to single locks.

## Three views

If you have a turnaround, use **Multi-reference**: a front view, and a side view with the nose to the right, a back view, or both. Cut each view into a file of its own. The character, the length and the size should be the same in all of them.

!loop anime-views.mp4 | Front, side and back lead to one result

The other views guide the outline. Small things, such as ties, ornaments and the exact place of a lock, can still differ.

## Shape the cut

Under **Shape** you choose what you are working on:

| | What it does |
|---|---|
| All | Length, width, thickness, tips and the fit of the whole cut |
| Region | Front, back, crown, left or right. A region can also be generated again. |
| Lock | Click one lock in the viewport. |
| Brush | **Grab**, **Comb**, **Lift**, **Push**, **Cut** and **Lengthen**. Drag over the hair. `Shift` and the wheel change the size, `Esc` cancels a stroke. |

!loop anime-shape.mp4 | The whole cut, by slider

`Ctrl` and a click on a slider set it back.

- **The hair floats:** raise *Root fit*.
- **The scalp shows through:** give it some *Clearance*, or more *Volume*.
- **Locks run into each other:** press **Auto Polish**. **Clear polish** takes it off again and leaves your own work alone.
- **A bun, a braid or a ponytail:** you find them under **Region > Back > Tie**.

### Back to the original

The button at the bottom of the panel switches between **Edited**, your version, and **Raw**, what was generated. While it says *Raw*, **Export > Save original files** keeps a copy of the original.

## The look

Switch the viewport to *Material Preview*. Choose **Anime Cel**, **Ink** or **Silk** to start from, then:

- **Color:** the color at the roots and at the tips.
- **Lines:** the drawn strokes.
- **Light:** shadow and shine. Try *Shadow softness* at 0.50 and *Layer shadow* at 0.30.
- **Unified:** the light runs on over neighboring locks instead of breaking at every edge. The mesh is not touched, and each row has its own switch.

!loop anime-shading.mp4 | The same mesh, without and with Unified

**Reference shine**, under *Light*, puts the highlights where they are in your picture. *Join highlights* goes from single strokes at 0 to one band at 1. *Band position* moves it up or down.

Work with **Live 1K**. When you like it, choose 1K, 2K or 4K and press **Apply look**. **Revert** throws the draft away.

## Rig and export

1. Open **Export** and set *Simplify*. Look at the number of triangles and at the outline.
2. Press **Preview motion**. Under **Motion**, beside it, set stiffness, drag, gravity and collision until the hair swings as you like it. Wind is only for the preview.
3. Press **Rig & Export**. It works on a copy, in the background. **Open export folder** takes you there.

!loop anime-motion.mp4 | The roots stay, the ends follow

| File | What it is |
|---|---|
| `Avatar.vrm`, `Avatar.blend` | The character with hair, rig and spring bones |
| `Hair_LOD0` to `Hair_LOD2` | The hair in three levels of detail, as GLB and FBX |
| `Hair_BaseColor.png`, `Hair_Normal.png`, `Hair_Roughness.png` | The textures. Keep them beside the FBX. |

In a game engine you set up the shader, the physics and the levels of detail yourself. Highlights, lines and colors are in the textures. The soft light of *Unified* and the fading with distance need a shader that does the same.

> Results and exports are in Blender's user folder. Copy what matters to your project before you take the add-on off or change to another Blender version.

## What your computer needs

| | At least | Better |
|---|---|---|
| Graphics card (Windows, Linux) | NVIDIA RTX 30 series, 8 GB | 12 GB or more |
| Memory (Windows, Linux) | 16 GB | 32 GB |
| Mac with Apple Silicon | 16 GB of memory | 24 GB |
| Disk | 40 GB free | |

On Windows you also need the *Microsoft Visual C++ 2015–2022 Redistributable (x64)*, on Windows and Linux a driver for CUDA 12.8. It does not run on AMD or Intel graphics, on Intel Macs, or on the processor alone.

## If something goes wrong

| What you see | Do this |
|---|---|
| The setup stops | Look at the free space and the connection. **Open setup log** shows which step it was. Then press **Retry installation**. |
| *VRM* is missing | Switch on **VRM format** in Preferences > Add-ons. |
| Not enough memory | Close other programs that use the graphics card. Take one portrait, one variation and 1K textures. |
| The hair is missing or turned | Look at the head you picked. Under **Create > Fit** you can set which way it faces. Switch to **Raw** to see the original. |
| The outline is odd | Take a portrait where nothing covers the hair, and try other seeds. For knots and braids add a back view. |
| The look of an old scene does not improve | Fit the hair once more. New fits give wide locks more room in the texture. |

To take the AI off again, use **Remove local AI** in the preferences. Your results stay.

Still stuck? Write to us from the page where you bought it, with your system, graphics card, Blender version and the message. Take private paths and pictures out first.

## Updates

Once a day the add-on looks whether there is a new version, if online access is allowed. Nothing is installed by itself. Get the new zip where you bought it, save your work, press **Stop AI**, install the zip over the old version and start Blender again.

## Licenses

Anime Hair Studio is GPL-3.0-or-later. The models SAM 3 and DINOv3 come with licenses of their own, which you read and accept during the setup. See that you may use your pictures and characters before you share the result. The character in the films is not included.
