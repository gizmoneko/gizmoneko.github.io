title: Minecraft World Generator
short: World Generator
line: Block worlds you can change at any time
needs: Blender 4.0 or newer · Cycles and Eevee
cover: world-generator

## Start here

One object holds a whole world: hills, water, trees, sand, clouds, or the caves below. Every setting is a slider, and the world follows at once. In Blender the add-on is called **Voxel Builder**.

!youtube -iJ0aN1bfS8 | The world generator at work | 4:09

### Install

1. In Blender open **Edit > Preferences > Add-ons**. In the menu at the top right choose **Install from Disk…** and pick `VoxelBuilder.zip`. Don't unpack it.
2. See that **Voxel Builder** is switched on.

## Your first world

1. Start a new file and delete the cube.
2. In the 3D Viewport press `N` and open the **Voxel Builder** tab.
3. Leave *Render Engine* on **Cycles** and press **Launch**. It takes a moment.
4. Click the world, then open the **Modifiers** tab (the wrench) in the Properties editor. All settings are there, under *Voxel Builder*.
5. Press `Z` and choose *Rendered* to see it with light and sky.

!loop voxel-land.mp4 | Another biome, a larger map, more water

> *Launch* replaces the World of your scene with a sky of its own and adds a sun. So begin in a new file and bring your own things in afterwards.

> Raise **Map Size** in small steps. It is 50 at first. At values like 500 Blender can run out of memory and close.

**Launch** is grey once a world is in the file. The blocks it is built from lie in the collection *Assets*, which is hidden. Leave them there.

### For Eevee

Launch with *Cycles*, then choose Eevee in the **Render** tab of the Properties editor. In Blender 5 the add-on shows an error if you launch with *Eevee*. The world is there all the same.

## Two builders

**Select the Builder** at the top of the modifier decides what you make:

| Builder | What you get |
|---|---|
| Biome Builder | A piece of land with everything on it |
| Cave Builder | Tunnels with ore in the walls |

## The land

Everything here is under **Biome Builder**.

| Setting | What it does |
|---|---|
| Flat World | No hills. |
| Clouds, Lakes, Terrain, Trees | Switch each of them on and off. *Terrain* is the grass and the flowers. |
| Interior Culling | Leaves out the faces nobody sees. Keep it on, it makes the world much lighter. |
| Map Size | How large the piece of land is. |
| Water Level | How high the water stands. −4 fits most worlds. |
| Fog, Fog Density | Mist over the land. |

### Hills and valleys

Under **Biome Settings** choose the **Biome Type**: *Mountains*, *Valleys* or *Meadow*. Further down each of them has settings of its own, such as height, scale and distortion.

- **Biome Seed** gives another world. The same number always gives the same one back.
- **Scroll X** and **Scroll Y** move the window over the land, so that you can look for a nice place.

!picture voxel-biomes.jpg | Four worlds from the same object

### Trees, water, sand

| Where | What you can change |
|---|---|
| Tree Settings | How many trees, how high, how thick the leaves. *Tree Spawn Threshold* says how high up the hill they grow. **No Leaves** leaves the bare trunks. |
| Lake Settings | Size and depth of the lakes. **Lava Lakes** fills them with lava. |
| Sand Settings | How far the beach goes, and how many plants grow on it. |
| Cloud Settings | Height, number and shape of the clouds. |
| Floor Settings | The layers of the ground, from grass down to bedrock. |

!picture voxel-pond.jpg | Sugar cane, flowers and trees close to the ground

**Ocean Modifier** and **Volumetric Clouds** are for Cycles only. *Volumetric Clouds* and *Fog* don't work together: use one of them.

## Your own blocks

Almost everything can be another object:

- **Ground:** *Floor 1* to *Floor 4* under **Floor Settings**. Each has to be a cube of exactly one block, with its scale applied.
- **Plants:** *Terrain 1* to *Terrain 5* under **Terrain Settings**. If one stands too high or too low, use its *Z Offset*. For more than five, put them into a collection and turn on **Use Collection**.
- **Trees:** *Tree Log Object* and *Leaf Object*, or only their materials.
- **Clouds and plants in the sand** have a slot of their own, too.

That is how a green valley becomes a desert with cactus or a cherry grove.

## Caves

Set **Select the Builder** to **Cave Builder**.

| Setting | What it does |
|---|---|
| Area | How large the block of stone is, from 40 to 200. Go up slowly. |
| Tunnel Density | How many tunnels. Good values lie between 2 and 20. |
| Tunnel Scale | How wide they are. |
| Tunnel Shape | The cut through a tunnel. *Custom Shape* takes your own. |
| Tunnel Seed | Other tunnels. |
| Fluid | Lava or water on the floor, with its height. |

**Stone Layer** and **Deep Slate Layer** hold the ores: coal, copper, iron, gold, lapis, emerald, redstone and diamond. Each can be switched off, made rarer or larger, and most of them can glow.

**Ore X Ray** hides the stone, and you see where the ore lies.

!picture voxel-caves.jpg | Tunnels, lava and ore. The last picture shows Ore X Ray

A cave is dark. Put a light inside and look for it with **Ore X Ray** on, or let the ore glow.

## Turn it into a mesh

To sculpt it, edit it by hand or take it to another program, choose **Object > Convert > Mesh**. You get one mesh with its materials and UVs. The sliders are gone after that, so save a copy first.

## If something goes wrong

| What you see | Do this |
|---|---|
| No settings | Click the world, then the wrench in the Properties editor. The *Voxel Builder* tab only holds **Launch**. |
| Settings are missing, for example *Select the Builder* | The world was made with Blender 4.4. Use that version or a newer one. |
| **Launch** is grey | There is a world in this file already. To start again, delete the object *VoxelBuilder*, or open a new file. |
| An error about `BLENDER_EEVEE_NEXT` | The world is there. Choose Eevee in the **Render** tab yourself. |
| Everything is grey | Press `Z` and choose *Rendered* or *Material Preview*. |
| Blender gets slow | Lower *Map Size*, keep *Interior Culling* on, and switch *Trees* and *Terrain* off while you work. |
| Blocks have gaps | Your own block isn't a cube of one block. Apply its scale with `Ctrl` `A`. |
| *Voxel Builder* stands in the add-on list twice | One is an older version. Remove it. |

Still stuck? Write to us from the page where you bought it, with your Blender version and the text of the message.

## Good to know

This is not an official Minecraft product. It is not approved by or associated with Mojang or Microsoft.
