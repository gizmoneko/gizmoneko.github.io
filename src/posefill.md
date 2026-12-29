title: PoseFill AI
line: Key poses to full animation, inside Blender
needs: Blender 4.5 or newer · Windows 10/11 · NVIDIA RTX 20 series or newer, 8 GB
cover: posefill

## Start here

You pose a few frames or type one sentence, and the frames in between are filled in on your own rig. Everything runs on your computer.

!film posefill-film.mp4 | The whole thing in half a minute

### Install

1. In Blender open **Edit > Preferences > Get Extensions**. In the menu at the top right choose **Install from Disk…** and pick the `posefill_ai` zip.
2. In the 3D Viewport press `N` and open the **PoseFill** tab.
3. Press **Install AI Engine**. The window shows the size, the folder and the licenses. Tick *I accept these licenses* and press **Install**.
4. When the panel says *AI engine installed*, you are ready.

The engine is one download of about 22 GB and takes about 30 GB on the disk. You can go on working meanwhile. Afterwards no internet is needed.

> The engine goes to `%LOCALAPPDATA%\PoseFill\engine`. For another drive set *Install location* in the add-on's preferences **before** you press Install.

To take it off again, use **Remove AI Engine** in the preferences. It deletes only what the installer put there.

## Your first animation

1. Select your character's **armature**, or any of its meshes, and press **Animate This Character**. Look at *Bones matched*: hips, legs and arms should be there.
2. Set the frame range on the timeline, up to 30 seconds.
3. Type what happens, for example `walks forward, stops and waves`, or pick one from *Ready-made motions*.
4. Press **Generate Motion**. The first result is on your character. Under **Results** you switch to the others.
5. Do you like one? Press **Keep**. It goes to *Saved motions*, and the next Generate leaves it alone.

The first Generate after starting Blender takes longer, because the model is loaded.

!loop posefill-dance.mp4 | “A person dances, raising both arms and spinning around.”

## Key poses

Pose the character on the frames that matter and press `I`: the first frame, the last one, any in between. The motion goes exactly through them.

!loop posefill-keys.mp4 | Four poses in, a whole move out

- **One limb only.** Key a single arm or foot on a frame, and only that one is held there. The rest moves freely.
- **Edit Key Poses** brings your poses back, with your IK and FK settings, so that you can change them.
- **The list** shows each pose and what it holds. A click jumps to it.
- **Characters that are animated already:** put timeline markers (`M`) on the frames to use.
- **Hands** you key, such as a fist or a pointing finger, stay on those frames.

## What to type

Say who does what, and how, in one plain sentence: `a person dances, raising both arms and spinning around`. One action at a time works best.

For a longer story use **Change Prompt Here** on a later frame: frame 1 `walks forward`, frame 90 `sits down`. Each part is made in turn and joined smoothly.

!youtube ox7c-QKZ_n8 | How to make AI animation actually work | 2:07
!chapters ox7c-QKZ_n8 | 0:17 Key poses from text | 0:29 One action per prompt | 0:45 Fix a floating jump | 1:09 Fix a spinning kick | 1:27 Fix a landing | 1:40 The last pose

## Paths, loops and timing

### Walk along a line

Draw a curve on the floor (`Shift` `A` > Curve) and pick it as *Path*. The character follows it at an even speed. The panel tells you when that speed means running.

!loop posefill-path.mp4 | The curve on the floor is the way

### Loops

Tick *Loop* and describe something that repeats, such as `walks forward`. You get a cycle without a seam, 0.7 to about 6 seconds long.

**In place**, next to it, takes the travel away, so the character stays on the spot for a game engine. It works for a single motion, too: a backflip lands where it took off. Height and spin stay.

### Change what is there

- **Redo Part:** set the preview range (`Alt` `P`) over a clumsy moment, and only that part is made again.
- **Mirror** makes a copy with left and right swapped.
- **Speed** makes a copy at half to double speed. For jumps you choose what stays: the height, real gravity, or plain slow motion.
- **Fit Timeline** sets the scene's range to the result.

## Layers

The **Layers** row switches each finishing touch on and off. The result on the screen changes right away.

### Physics

Jumps, flips and falls follow real gravity.

!loop posefill-physics.mp4 | Left off, right on

### Loose parts

Hair, skirts, tails, capes and ribbons swing with the body. *Looseness* makes them looser or tighter. They are found by the names of their bones, or by VRM spring bones.

!loop posefill-loose.mp4 | Left off, right on

### Collisions

Hands and arms stay outside the body, measured on your mesh.

!loop posefill-collisions.mp4 | Left off, right on

### Face and mouth

Blinks, eye movement and moods come from what you typed. The mouth has three settings: Auto, Talk and Closed. **Talk** follows a sound strip in the Video Sequencer, if there is one, otherwise the text. The face needs VRoid/VRM shapes or the jaw of a Rigify face.

!loop posefill-talk.mp4 | Talks, and looks at your camera

### The others

| Layer | What it does |
|---|---|
| Feet planted | Feet on the ground do not slide. |
| Hands | Relaxed hands, fists, pointing, hands on hips. |
| Look at | Head and eyes follow an object or a character. Press **Fit Again** after moving the target. |

## Export

**Export FBX…** writes the character with the motion you see, and if you like every saved motion, each as its own take. Choose *Unity* or *Unreal*. *Deform bones only* leaves the control bones out.

## A character without a rig

1. Select the model's meshes. It should stand upright in a T or A pose.
2. **Place Joint Guides** puts a marker on each joint.
3. Move the ones that are off (`G`). With *Mirror left to right* you only fix one side.
4. **Build Rig** makes the skeleton and binds the mesh. You can animate right away.

## Which rigs work

Mixamo, Unreal mannequin, Rigify and Auto-Rig Pro (IK or FK), VRoid and VRM, MakeHuman and MPFB, the bone names of Character Creator and Daz Genesis. Others are matched by the shape of the skeleton.

Is a bone matched wrong? Fix it under *Bones matched* and press **Save Bone Mapping**. The next character with that rig is matched the same way.

On Rigify and Auto-Rig Pro the motion is keyed on the FK controls. While a result is shown the limbs are on FK. **Edit Keys** puts your switches back.

## Memory and speed

The part that reads your text comes in several sizes. By itself PoseFill takes the one that fits the free memory of your graphics card. The motions match the text equally well in all of them.

| Free on the card | Text part | Uses about |
|---|---|---|
| 17 GB | full | 16 GB |
| 10 GB | 8-bit | 9 GB |
| 6.5 GB | 4-bit | 6 GB |
| less | runs on the processor | 16 GB of normal memory, much slower |

- **Text understanding runs on**, in the preferences, lets you choose yourself.
- **Free GPU Memory** empties the card at once. After 15 idle minutes it happens by itself.
- Fewer *Samples* is faster and needs less memory.
- The same text again is faster: it has been read already.

## If something goes wrong

| It says | Do this |
|---|---|
| *Not enough disk space* | Make room, or set *Install location* to another drive. |
| *Install failed … (see Log)* | Mostly a dropped connection. Press Install again, it goes on where it stopped. |
| *Your GPU ran out of memory* | Close other programs that use the card, lower *Samples*, or set *Text understanding runs on* to CPU. |
| *The AI engine is taking very long to start* | Preferences > **Open Server Log**, or press **Restart AI Engine**. |
| *Another program uses the AI engine's port* | Change *Port* in the preferences, then restart the engine. |
| *Match the hips, legs and arms first* | Open *Bones matched* and fill in what is missing. |
| Feet or hands look off | Look at *Bones matched*: mostly left and right are swapped, or a bone was missed. |

Still stuck? Write to us from the page where you bought it, and attach `logs\install.log` from the engine's folder.

## Licenses

PoseFill AI is GPL-3.0-or-later. The engine comes from its official sources after you accept its licenses: NVIDIA Kimodo (Apache-2.0), the Kimodo-SOMA motion model (licensed by NVIDIA Corporation under the NVIDIA Open Model License), SOMA-X (Apache-2.0), LLM2Vec (MIT) and Meta Llama 3 8B Instruct (Meta Llama 3 Community License). Built with Meta Llama 3. The motions you make are yours, for commercial work, too.
